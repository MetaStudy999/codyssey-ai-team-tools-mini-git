"""구조 변경 이후 기존 import와 상태 보호를 확인한다."""
import unittest
from datetime import datetime

import main
import graph
import repository
import search_index
import sorting
from src.mini_git import cli, graph as graph_impl, repository as repository_impl
from src.mini_git import search_index as index_impl, sorting as sorting_impl


class CompatibilityTests(unittest.TestCase):
    def test_legacy_imports_reference_real_implementation(self):
        self.assertIs(main.MiniGit, cli.MiniGit)
        self.assertIs(main.repl, cli.repl)
        self.assertIs(repository.Repository, repository_impl.Repository)
        self.assertIs(repository.Commit, repository_impl.Commit)
        self.assertIs(graph.shortest_path, graph_impl.shortest_path)
        self.assertIs(search_index.SearchIndex, index_impl.SearchIndex)
        self.assertIs(sorting.merge_sort, sorting_impl.merge_sort)

    def test_invalid_timestamp_does_not_change_repository(self):
        repo = repository.Repository('Alice')
        first = repo.commit('first')
        with self.assertRaisesRegex(ValueError, 'timezone-aware'):
            repo.add_commit('invalid', (first.hash,), datetime(2026, 12, 16))
        self.assertEqual(list(repo.commits), [first.hash])
        self.assertEqual(repo.search_keyword('invalid'), [])
        self.assertEqual(repo.branches, {'main': first.hash})

    def test_commit_mapping_is_read_only(self):
        repo = repository.Repository('Alice')
        first = repo.commit('first')
        with self.assertRaises(TypeError):
            repo.commits[first.hash] = None
        self.assertIs(repo.get(first.hash), first)
