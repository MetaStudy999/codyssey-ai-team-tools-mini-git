import ast
import unittest
from tests.common import ROOT


class SourceTests(unittest.TestCase):
    def test_only_allowed_imports_and_no_standard_sort_calls(self):
        # 호환 진입점뿐 아니라 제품의 실제 구현 전체를 확인한다.
        modules = {'main', 'repository', 'graph', 'sorting', 'search_index', 'cli'}
        allowed_imports = modules | {'shlex', 'dataclasses', 'datetime', 'types', 'typing'}
        allowed_imports |= {'src.mini_git.' + name for name in modules}
        paths = [ROOT / (name + '.py') for name in modules if name != 'cli']
        paths.extend((ROOT / 'src').rglob('*.py'))
        for path in paths:
            with self.subTest(module=path.relative_to(ROOT)):
                source = path.read_text(encoding='utf-8')
                for node in ast.walk(ast.parse(source, feature_version=(3, 10))):
                    if isinstance(node, ast.Import):
                        self.assertTrue(all(alias.name in allowed_imports for alias in node.names))
                    if isinstance(node, ast.ImportFrom):
                        self.assertIn(node.module, allowed_imports)
                    if isinstance(node, ast.Name):
                        self.assertNotEqual(node.id, 'sorted')
                    if isinstance(node, ast.Attribute):
                        self.assertNotEqual(node.attr, 'sort')
