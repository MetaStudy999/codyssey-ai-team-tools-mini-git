import unittest
from dataclasses import FrozenInstanceError
from datetime import timezone
from src.mini_git.cli import MiniGit
from src.mini_git.repository import Repository
from tests.common import BRANCH_FLOW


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
