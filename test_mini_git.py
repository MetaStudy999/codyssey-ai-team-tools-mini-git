import ast
import subprocess
import sys
import unittest
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone
from itertools import combinations, product
from pathlib import Path

from graph import ancestors, parent_first, shortest_path
from main import MiniGit
from repository import Commit, Repository
from sorting import merge_sort


ROOT = Path(__file__).resolve().parent
BRANCH_FLOW = (
    'INIT "Alice Kim"', 'COMMIT "Initial commit"', 'BRANCH feature',
    'SWITCH feature', 'COMMIT "Login login"', 'SWITCH main', 'COMMIT "Payment feature"',
)


def log_ids(output):
    return [line.split()[1] for line in output.splitlines() if line.startswith('commit ')]


class RepositoryTests(unittest.TestCase):
    def test_initial_state(self):
        repo = Repository('Alice Kim')
        self.assertEqual(repo.branches, {'main': None})
        self.assertEqual(repo.head, 'main')
        self.assertEqual(repo.author, 'Alice Kim')
        self.assertEqual(len(repo), 0)
        root = repo.commit('Root')
        self.assertEqual(root.parents, ())
        self.assertEqual(root.author, repo.author)
        self.assertIs(root.timestamp.tzinfo, timezone.utc)
        with self.assertRaises(FrozenInstanceError):
            root.parents = (root.hash,)

    def test_branch_updates_only_its_tip(self):
        repo = Repository('Alice Kim')
        root = repo.commit('Root')
        repo.branch('feature')
        self.assertEqual(repo.branches, {'main': root.hash, 'feature': root.hash})
        self.assertEqual(repo.head, 'main')
        repo.switch('feature')
        left = repo.commit('Left')
        repo.switch('main')
        right = repo.commit('Right')
        self.assertEqual(left.parents, (root.hash,))
        self.assertEqual(right.parents, (root.hash,))
        self.assertEqual(repo.branches, {'main': right.hash, 'feature': left.hash})

    def test_invalid_parent_references_preserve_graph_and_indexes(self):
        repo = Repository('Alice')
        root = repo.commit('Root')
        for parents in [('c000002',), (root.hash, root.hash)]:
            with self.subTest(parents=parents), self.assertRaises(ValueError):
                repo.add_commit('invalid', parents)
        self.assertEqual(repo.branches, {'main': root.hash})
        self.assertEqual(list(repo.commits), [root.hash])
        self.assertEqual(repo.search_keyword('invalid'), [])
        self.assertEqual(repo.search_author('Alice'), [root])

    def test_ids_are_reproducible_and_collision_is_skipped(self):
        repo = Repository('Alice')
        root = repo.commit('Root')
        repo._counter = 0  # Force the next candidate to collide with an existing ID.
        left = repo.commit('Left')
        self.assertEqual((root.hash, left.hash), ('c000001', 'c000002'))
        self.assertIs(repo.get(root.hash), root)
        self.assertEqual(Repository('Bob').commit('Other root').hash, root.hash)

    def test_reinitialization_clears_history_without_reusing_ids(self):
        git = MiniGit()
        for line in BRANCH_FLOW:
            git.execute(line)
        git.execute('INIT Bob')
        self.assertEqual(git.repo.branches, {'main': None})
        self.assertEqual(git.repo.head, 'main')
        self.assertEqual(git.execute('LOG'), '')
        self.assertEqual(git.execute('SEARCH login'), 'Found 0 commits')
        self.assertEqual(git.execute('SEARCH --author="Alice Kim"'), 'Found 0 commits')
        self.assertEqual(git.execute('ANCESTORS c000001'), 'Unknown commit: c000001')
        self.assertEqual(git.execute('COMMIT new'), '[main c000004] new')

    def test_index_normalizes_tokens_and_preserves_exact_author(self):
        repo = Repository('Alice Kim')
        one = repo.commit('LOGIN Login, login')
        repo.author = 'Bob'
        two = repo.commit('Login integration')
        self.assertEqual(repo.search_keyword('LoGiN'), [one, two])
        self.assertEqual(repo.search_keyword('login,'), [one])
        self.assertEqual(repo.search_keyword('log'), [])
        self.assertEqual(repo.search_author('Alice Kim'), [one])
        self.assertEqual(repo.search_author('alice kim'), [])

    def test_quoted_phrase_checks_order_and_word_boundaries(self):
        git = MiniGit()
        git.execute('INIT Alice')
        for message in ('fix  login now', 'login fix', 'fix slow login', 'fix login,', 'FIX login'):
            git.execute(f'COMMIT "{message}"')
        self.assertEqual(git.execute('SEARCH "Fix login"'),
                         'Found 2 commits:\nc000001: fix  login now\nc000005: FIX login')


class GraphAndSortingTests(unittest.TestCase):
    def setUp(self):
        self.repo = Repository('Alice')
        self.root = self.repo.add_commit('root')
        self.left = self.repo.add_commit('left', (self.root.hash,))
        self.right = self.repo.add_commit('right', (self.root.hash,))
        self.join = self.repo.add_commit('join', (self.right.hash, self.left.hash))
        self.island = self.repo.add_commit('island')

    def test_parent_first_checks_every_edge_in_shuffled_graph(self):
        nodes = dict(reversed(tuple(self.repo.commits.items())))
        result = parent_first(nodes)
        positions = {node.hash: i for i, node in enumerate(result)}
        self.assertEqual(len(result), len(nodes))
        self.assertEqual(set(positions), set(nodes))
        for node in result:
            for parent in node.parents:
                self.assertLess(positions[parent], positions[node.hash])

    def test_topological_log_detects_a_cycle(self):
        node = Commit('cycle', 'self', 'Alice', self.root.timestamp, ('cycle',))
        with self.assertRaisesRegex(ValueError, 'cycle detected'):
            parent_first({node.hash: node})

    def test_path_chooses_shortest_and_breaks_ties_in_both_directions(self):
        nodes = self.repo.commits
        for start, end in [(self.root, self.join), (self.join, self.root)]:
            self.assertEqual(shortest_path(nodes, start.hash, end.hash),
                             f'{start.hash}->{self.left.hash}->{end.hash}')
        self.assertEqual(shortest_path(nodes, self.join.hash, self.right.hash),
                         f'{self.join.hash}->{self.right.hash}')

    def test_path_compares_full_segments_when_one_id_prefixes_another(self):
        parents = {'S': (), 'a': ('S',), 'a-': ('S',), 'T': ('a', 'a-')}
        nodes = {name: Commit(name, name, 'Alice', self.root.timestamp, refs)
                 for name, refs in parents.items()}
        self.assertEqual(shortest_path(nodes, 'S', 'T'), 'S->a-->T')

    def test_path_disconnected_and_same_node(self):
        nodes = self.repo.commits
        self.assertIsNone(shortest_path(nodes, self.island.hash, self.root.hash))
        self.assertEqual(shortest_path(nodes, self.root.hash, self.root.hash), self.root.hash)

    def test_path_matches_exhaustive_small_graphs(self):
        ids = ('S', 'a', 'a-', 'b', 'T')
        possible_edges = tuple(combinations(ids, 2))
        for selected in product((False, True), repeat=len(possible_edges)):
            parents = {commit_hash: [] for commit_hash in ids}
            neighbors = {commit_hash: [] for commit_hash in ids}
            for (parent, child), include in zip(possible_edges, selected):
                if include:
                    parents[child].append(parent)
                    neighbors[child].append(parent)
                    neighbors[parent].append(child)
            nodes = {key: Commit(key, key, 'Alice', self.root.timestamp, tuple(refs))
                     for key, refs in parents.items()}
            for start, end in product(ids, repeat=2):
                # The reference enumerates every simple path and ranks the full strings.
                paths = []
                stack = [(start,)]
                while stack:
                    path = stack.pop()
                    if path[-1] == end:
                        paths.append((len(path), '->'.join(path)))
                    else:
                        stack.extend(path + (neighbor,) for neighbor in neighbors[path[-1]]
                                     if neighbor not in path)
                expected = min(paths)[1] if paths else None
                self.assertEqual(shortest_path(nodes, start, end), expected,
                                 (parents, start, end))

    def test_all_ancestors_without_duplicates_or_child_edges(self):
        result = ancestors(self.repo.commits, self.join.hash)
        self.assertCountEqual(result, [self.root.hash, self.left.hash, self.right.hash])
        self.assertEqual(ancestors(self.repo.commits, self.left.hash), [self.root.hash])
        self.assertEqual(ancestors(self.repo.commits, self.root.hash), [])

    def test_stable_sort_keeps_ties_and_leaves_input_unchanged(self):
        values = [(2, 'first'), (1, 'middle'), (2, 'last')]
        self.assertEqual(merge_sort(values, key=lambda value: value[0]),
                         [(1, 'middle'), (2, 'first'), (2, 'last')])
        self.assertEqual(values, [(2, 'first'), (1, 'middle'), (2, 'last')])
        self.assertEqual(merge_sort([], key=lambda value: value), [])

    def test_log_date_and_author_orders_are_independent_of_parent_order(self):
        git = MiniGit()
        git.execute('INIT Zara')
        repo = git.repo
        early = datetime(2025, 1, 1, tzinfo=timezone.utc)
        late = datetime(2025, 1, 2, tzinfo=timezone.utc)
        parent = repo.add_commit('Parent', timestamp=late)
        repo.author = 'Alice'
        child = repo.add_commit('Child', (parent.hash,), timestamp=early)
        other = repo.add_commit('Other', timestamp=late)
        self.assertEqual(log_ids(git.execute('LOG')), [parent.hash, other.hash, child.hash])
        self.assertEqual(log_ids(git.execute('LOG --sort-by=date')),
                         [child.hash, parent.hash, other.hash])
        self.assertEqual(log_ids(git.execute('LOG --sort-by=author')),
                         [child.hash, other.hash, parent.hash])


class CommandTests(unittest.TestCase):
    def test_errors_do_not_change_state(self):
        git = MiniGit()
        self.assertEqual(git.execute('LOG'), 'Repository not initialized')
        for line in BRANCH_FLOW:
            git.execute(line)
        cases = {
            'COMMIT': 'Invalid args', 'COMMIT " "': 'Invalid args',
            'COMMIT "': 'Invalid args', 'PATH c000001': 'Invalid args',
            'LOG --sort-by=bad': 'Invalid args', 'LOG --sort-by=date x': 'Invalid args',
            'SEARCH --author=': 'Invalid args', 'SEARCH --author Alice': 'Invalid args',
            'SWITCH missing': 'Unknown branch: missing', 'BRANCH main': 'Branch already exists: main',
            'PATH missing also-missing': 'Unknown commit: missing',
            'PATH c000001 missing': 'Unknown commit: missing',
            'ANCESTORS missing': 'Unknown commit: missing', 'bad': 'Unknown command: BAD',
        }
        for command, expected in cases.items():
            with self.subTest(command=command):
                self.assertEqual(git.execute(command), expected)
        self.assertEqual(len(git.repo), 3)
        self.assertEqual(git.repo.head, 'main')
        self.assertEqual(git.repo.branches, {'main': 'c000003', 'feature': 'c000002'})

    def test_cli_no_path_between_independent_branch_roots(self):
        git = MiniGit()
        for line in ('INIT Alice', 'BRANCH other', 'COMMIT root', 'SWITCH other', 'COMMIT separate'):
            git.execute(line)
        self.assertEqual(git.execute('PATH c000001 c000002'), 'No path')
        self.assertEqual(git.execute('PATH c000002 c000002'), 'Path: c000002')
        self.assertEqual(git.execute('ANCESTORS c000002'), '(no ancestors)')


class ProcessTests(unittest.TestCase):
    def run_cli(self, *lines):
        result = subprocess.run([sys.executable, '-B', 'main.py'], cwd=ROOT,
                                input='\n'.join(lines) + '\n', text=True,
                                capture_output=True, timeout=5)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        return result.stdout

    def test_full_flow_through_entry_point(self):
        output = self.run_cli(*BRANCH_FLOW, 'lOg', 'PATH c000002 c000003', 'ANCESTORS c000002',
                              'SEARCH LOGIN', 'SEARCH --author="Alice Kim"',
                              'LOG --sort-by=date', 'LOG --sort-by=author', 'QUIT')
        self.assertIn('Current branch: main\nCurrent user: Alice Kim', output)
        self.assertIn('mini-git> [feature c000002] Login login', output)
        self.assertIn('mini-git> [main c000003] Payment feature', output)
        self.assertRegex(output, r'commit c000001 \(Alice Kim, [^\n]+\)\nInitial commit')
        self.assertIn('mini-git> Path: c000002->c000001->c000003', output)
        self.assertIn('mini-git> c000001\n', output)
        self.assertIn('Found 1 commits:\nc000002: Login login', output)
        self.assertIn('Found 3 commits:', output)
        self.assertEqual(output.count('commit c000001 ('), 3)

    def test_invalid_input_continues_and_exit_stops_processing(self):
        output = self.run_cli('', 'INIT Alice', 'COMMIT "', 'SWITCH absent',
                              'COMMIT recovered', 'eXiT', 'COMMIT after-exit')
        self.assertIn('mini-git> Invalid args', output)
        self.assertIn('Unknown branch: absent', output)
        self.assertIn('[main c000001] recovered', output)
        self.assertNotIn('after-exit', output)

    def test_end_of_input_exits_cleanly(self):
        self.assertIn('[main c000001] eof', self.run_cli('INIT Alice', 'COMMIT eof'))


class SourceTests(unittest.TestCase):
    def test_only_allowed_imports_and_no_standard_sort_calls(self):
        modules = {'main', 'repository', 'graph', 'sorting', 'search_index'}
        allowed_imports = modules | {'shlex', 'dataclasses', 'datetime', 'types'}
        for module in modules:
            with self.subTest(module=module):
                source = (ROOT / f'{module}.py').read_text(encoding='utf-8')
                for node in ast.walk(ast.parse(source, feature_version=(3, 10))):
                    if isinstance(node, ast.Import):
                        self.assertTrue(all(alias.name in allowed_imports for alias in node.names))
                    if isinstance(node, ast.ImportFrom):
                        self.assertIn(node.module, allowed_imports)
                    if isinstance(node, ast.Name):
                        self.assertNotEqual(node.id, 'sorted')
                    if isinstance(node, ast.Attribute):
                        self.assertNotEqual(node.attr, 'sort')


if __name__ == '__main__':
    unittest.main()
