"""설명용 성능 측정: 입력 100/1000개에서 색인 검색과 전체 순회를 비교한다."""
from pathlib import Path
import sys
from time import perf_counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.mini_git.repository import Repository


def measure(action, repeats=500):
    start = perf_counter()
    for _ in range(repeats):
        action()
    return (perf_counter() - start) * 1000 / repeats


def main():
    print("N,candidates,index_ms,scan_ms (500회 평균)")
    for count in (100, 1000):
        repo = Repository('Benchmark')
        for index in range(count):
            repo.commit(f'item {index}' + (' unique' if index == count - 1 else ''))
        indexed = lambda: repo.search_keyword('unique')
        scanned = lambda: [node for node in repo.commits.values()
                           if 'unique' in node.message.lower().split()]
        assert indexed() == scanned()
        print(f'{count},{len(indexed())},{measure(indexed):.6f},{measure(scanned):.6f}')


if __name__ == '__main__':
    main()
