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

    def test_branch_and_head_are_read_only_with_normal_switch(self):
        repo = repository.Repository('Alice')
        first = repo.commit('first')
        repo.branch('feature')
        with self.assertRaises(TypeError):
            repo.branches['main'] = 'missing'
        with self.assertRaises(AttributeError):
            repo.branches = {}
        with self.assertRaises(AttributeError):
            repo.head = 'missing'
        repo.switch('feature')
        second = repo.commit('second')
        self.assertEqual(repo.head, 'feature')
        self.assertEqual(repo.branches, {'main': first.hash, 'feature': second.hash})

    def test_branch_views_are_updated_only_by_repository(self):
        repo = repository.Repository('Alice')
        view = repo.branches
        first = repo.commit('first')
        self.assertEqual(view['main'], first.hash)
        repo.branch('feature')
        self.assertIn('feature', view)
        repo.reset('Bob')
        self.assertEqual(dict(repo.branches), {'main': None})
        self.assertEqual(repo.head, 'main')

    def test_search_index_returns_immutable_snapshots(self):
        repo = repository.Repository('Alice')
        index = search_index.SearchIndex()
        first = repo.commit('login login feature')
        second = repo.commit('login feature complete')
        for node in (first, second):
            index.add(node)
        author_ids = index.author_ids('Alice')
        word_ids = index.keyword_ids('login')
        phrase_ids = index.keyword_ids('login feature')
        self.assertEqual(author_ids, (first.hash, second.hash))
        self.assertEqual(word_ids, author_ids)
        self.assertEqual(phrase_ids, author_ids)
        for result in (author_ids, word_ids, phrase_ids):
            with self.assertRaises(TypeError):
                result[0] = 'missing'
        third = repo.commit('login')
        index.add(third)
        self.assertEqual(word_ids, (first.hash, second.hash))
        self.assertEqual(index.keyword_ids('login'), (first.hash, second.hash, third.hash))
        self.assertEqual(index.keyword_ids(''), ())
        self.assertEqual(index.keyword_ids('absent'), ())
        self.assertEqual(index.author_ids('unknown'), ())

    def test_in_process_repl_exit_and_blank_line(self):
        git = cli.MiniGit()
        lines = iter(['', 'INIT Alice', 'COMMIT initial', 'exit', 'COMMIT should-not-run'])
        output = []
        cli.repl(git, reader=lambda prompt: next(lines), writer=output.append)
        self.assertEqual(output[-1], '[main c000001] initial')
        self.assertEqual(len(git.repo), 1)

    def test_in_process_repl_eof_and_keyboard_interrupt(self):
        for error in (EOFError, KeyboardInterrupt):
            with self.subTest(error=error):
                def reader(prompt):
                    raise error
                output = []
                cli.repl(reader=reader, writer=output.append)
                self.assertEqual(output, [])

    def test_blank_direct_command_and_empty_search(self):
        git = cli.MiniGit()
        self.assertEqual(git.execute(''), 'Invalid args')
        self.assertIn('Initialized', git.execute('INIT Alice'))
        self.assertEqual(git.execute('SEARCH missing'), 'Found 0 commits')
