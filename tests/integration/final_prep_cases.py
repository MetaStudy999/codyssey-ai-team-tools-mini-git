"""최종 평가 준비: 오류 조건·분기·검색·실행 계약의 보완 시험."""
import subprocess
import sys
import unittest
from scripts.benchmark_branches import build_graph, verify
from src.mini_git.cli import MiniGit
from tests.common import ROOT


class FinalPrepTests(unittest.TestCase):
    def test_author_option_missing_or_blank_preserves_state(self):
        git = MiniGit()
        git.execute('INIT Alice')
        git.execute('COMMIT first')
        for command in ('SEARCH --author', 'SEARCH "--author=   "'):
            with self.subTest(command=command):
                self.assertEqual(git.execute(command), 'Invalid args')
        self.assertEqual(git.repo.search_author('Alice')[0].message, 'first')
        self.assertEqual(git.repo.branches, {'main': 'c000001'})

    def test_search_phrase_intersection_and_repeated_token(self):
        git = MiniGit()
        git.execute('INIT Alice')
        for message in ('login login feature', 'login feature', 'feature login', 'login'):
            git.execute(f'COMMIT "{message}"')
        cases = {'login login': ['c000001'], 'login feature': ['c000001', 'c000002'],
                 'feature login': ['c000003'], 'login absent': [],
                 'login login login': []}
        for query, expected in cases.items():
            with self.subTest(query=query):
                self.assertEqual([node.hash for node in git.repo.search_keyword(query)], expected)

    def test_graph_many_diamonds_against_constructed_expected_values(self):
        repo, start, end, expected = build_graph(100)
        verify(repo, start, end, expected)

    def test_module_entry_point_and_eof(self):
        result = subprocess.run([sys.executable, '-B', '-m', 'src.mini_git.cli'],
                                cwd=ROOT, input='INIT Alice\nCOMMIT first\n',
                                text=True, capture_output=True, timeout=5)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        self.assertIn('[main c000001] first', result.stdout)

    def test_unknown_command_and_invalid_sort_do_not_prevent_recovery(self):
        git = MiniGit()
        git.execute('INIT Alice')
        self.assertEqual(git.execute('LOG --sort-by=unknown'), 'Invalid args')
        self.assertEqual(git.execute('MERGE feature'), 'Unknown command: MERGE')
        self.assertEqual(git.execute('DIFF a b'), 'Unknown command: DIFF')
        self.assertEqual(git.execute('COMMIT recovery'), '[main c000001] recovery')
