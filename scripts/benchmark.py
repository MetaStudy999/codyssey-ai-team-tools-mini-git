"""표준 라이브러리만 사용한 Mini Git 성능·메모리 실측."""
import argparse
from pathlib import Path
from statistics import median
import sys
from time import perf_counter
import tracemalloc

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.mini_git.graph import parent_first, shortest_path
from src.mini_git.repository import Repository
from src.mini_git.sorting import merge_sort


def measure(action, repeats):
    """반복 호출별 실행 시간 중앙값(밀리초)."""
    action()
    samples = []
    for _ in range(repeats):
        start = perf_counter()
        action()
        samples.append((perf_counter() - start) * 1000)
    return median(samples)


def build(count):
    repo = Repository('Alice')
    for index in range(count):
        repo.author = 'Bob' if index % 10 == 0 else 'Alice'
        message = f'common item {index}'
        if index % 10 == 0:
            message += ' login feature'
        if index == count - 1:
            message += ' unique'
        repo.commit(message)
    return repo


def full_scan_keyword(repo, query):
    """제품과 같은 토큰·연속 구문 의미를 사용하여 전체 순회한다."""
    words = tuple(query.lower().split())
    matches = []
    for node in repo.commits.values():
        tokens = tuple(node.message.lower().split())
        if words and any(tokens[i:i + len(words)] == words
                         for i in range(len(tokens) - len(words) + 1)):
            matches.append(node)
    return matches


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sizes', nargs='+', type=int, default=[100, 1000, 10000])
    parser.add_argument('--repeats', type=int, default=15)
    args = parser.parse_args()
    if args.repeats < 1 or any(count < 1 for count in args.sizes):
        parser.error('sizes and repeats must be positive')

    print(f'Python {sys.version.split()[0]}; median of {args.repeats} measured calls')
    print('N,scenario,results,index_ms,scan_ms')
    for count in args.sizes:
        tracemalloc.start()
        repo = build(count)
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        for query in ('unique', 'common', 'login feature', 'absent'):
            indexed = lambda: repo.search_keyword(query)
            scanned = lambda: full_scan_keyword(repo, query)
            expected = scanned()
            assert indexed() == expected, (count, query)
            print(f'{count},{query},{len(expected)},{measure(indexed, args.repeats):.6f},'
                  f'{measure(scanned, args.repeats):.6f}')
        indexed = lambda: repo.search_author('Bob')
        scanned = lambda: [node for node in repo.commits.values() if node.author == 'Bob']
        expected = scanned()
        assert indexed() == expected, (count, 'author')
        print(f'{count},author Bob,{len(expected)},{measure(indexed, args.repeats):.6f},'
              f'{measure(scanned, args.repeats):.6f}')

        nodes = repo.commits
        first, last = next(iter(nodes)), repo.branches['main']
        print(f'{count},MEMORY_KiB,{current / 1024:.1f},{peak / 1024:.1f}')
        print(f'{count},GRAPH_LOG_PATH_SORT_ms,'
              f'{measure(lambda: parent_first(nodes), args.repeats):.6f},'
              f'{measure(lambda: shortest_path(nodes, first, last), args.repeats):.6f},'
              f'{measure(lambda: merge_sort(list(nodes.values()), lambda node: node.author), args.repeats):.6f}')


if __name__ == '__main__':
    main()
