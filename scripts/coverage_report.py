"""표준 라이브러리 trace로 제품 5개 모듈의 실행 줄 커버리지를 측정한다."""
from pathlib import Path
import re
import sys
import tempfile
import trace
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
MODULES = ('cli', 'repository', 'graph', 'search_index', 'sorting')


def run_tests():
    """모듈 import부터 추적하도록 시험 검색 및 실행을 함께 수행한다."""
    suite = unittest.defaultTestLoader.discover(str(ROOT))
    return unittest.TextTestRunner(verbosity=1).run(suite)


def main():
    print(sys.version.split()[0], flush=True)
    tracer = trace.Trace(count=True, trace=False, ignoredirs=(sys.base_prefix,))
    result = tracer.runfunc(run_tests)
    if not result.wasSuccessful():
        return 1

    observed = tracer.results().counts
    total_hit = total_lines = 0
    print('module,covered,executable,line_coverage,uncovered_lines')
    for name in MODULES:
        source = ROOT / 'src' / 'mini_git' / (name + '.py')
        counts = {key: count for key, count in observed.items()
                  if Path(key[0]).resolve() == source}
        if not counts:
            raise RuntimeError(f'No traced lines: {source}')
        # 임시 폴더에서 표준 trace의 줄별 보고서를 읽고 합계만 출력한다.
        with tempfile.TemporaryDirectory() as folder:
            trace.CoverageResults(counts=counts).write_results(
                show_missing=True, summary=False, coverdir=folder)
            reports = list(Path(folder).glob('*.cover'))
            if len(reports) != 1:
                raise RuntimeError(f'Unexpected report count for {name}')
            lines = reports[0].read_text(encoding='utf-8').splitlines()
        hit = sum(bool(re.match(r'^\s*\d+: ', line)) for line in lines)
        missing = [str(i) for i, line in enumerate(lines, 1)
                   if line.startswith('>>>>>> ')]
        executable = hit + len(missing)
        total_hit += hit
        total_lines += executable
        print(f'{name},{hit},{executable},{hit / executable:.1%},{";".join(missing) or "-"}')
    print(f'TOTAL,{total_hit},{total_lines},{total_hit / total_lines:.1%}')
    print('Scope: in-process executable lines in five product modules; not branch coverage or child-process coverage.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
