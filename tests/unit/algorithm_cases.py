import unittest
from datetime import datetime, timezone
from itertools import combinations, product
from src.mini_git.graph import ancestors, parent_first, shortest_path
from src.mini_git.repository import Commit, Repository
from src.mini_git.cli import MiniGit
from src.mini_git.sorting import merge_sort
from tests.common import log_ids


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
