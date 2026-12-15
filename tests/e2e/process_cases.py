import subprocess
import sys
import unittest
from tests.common import ROOT, BRANCH_FLOW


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
