import unittest
from src.mini_git.cli import MiniGit
from tests.common import BRANCH_FLOW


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
