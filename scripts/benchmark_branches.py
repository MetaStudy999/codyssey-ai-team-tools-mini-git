"""다이아몬드가 반복되는 분기·합류 그래프의 정확성과 성능을 측정한다."""
import argparse
from pathlib import Path
from statistics import median
import sys
from time import perf_counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.mini_git.graph import ancestors, parent_first, shortest_path
from src.mini_git.repository import Repository


def build_graph(count):
    """1+3k개 커밋. 각 단계에서 좌우 분기 후 두 부모를 가진 노드로 합류."""
    if count < 4 or (count - 1) % 3:
        raise ValueError('count must equal 1+3k, k >= 1')
    repo = Repository('Alice')
    root = repo.add_commit('root')
    tip = root
    expected_path = [root.hash]
    for _ in range((count - 1) // 3):
        left = repo.add_commit('left', (tip.hash,))
        right = repo.add_commit('right', (tip.hash,))
        tip = repo.add_commit('join', (left.hash, right.hash))
        expected_path.extend((left.hash, tip.hash))
    return repo, root.hash, tip.hash, '->'.join(expected_path)


def verify(repo, start, end, expected_path):
    """구성 규칙에서 독립적으로 도출한 기대값을 실제 탐색과 비교."""
    nodes = repo.commits
    log = parent_first(nodes)
    positions = {node.hash: i for i, node in enumerate(log)}
    assert len(log) == len(positions) == len(nodes)
    assert all(positions[parent] < positions[node.hash]
               for node in log for parent in node.parents)
    assert shortest_path(nodes, start, end) == expected_path
    parents = ancestors(nodes, end)
    assert len(parents) == len(nodes) - 1
    assert set(parents) == set(nodes) - {end}


def measure(action, repeats):
    action()  # warm-up
    samples = []
    for _ in range(repeats):
        start = perf_counter()
        action()
        samples.append((perf_counter() - start) * 1000)
    return median(samples)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sizes', type=int, nargs='+', default=[100, 1000, 10000])
    parser.add_argument('--repeats', type=int, default=7)
    args = parser.parse_args()
    if args.repeats < 1 or any(n < 4 or (n - 1) % 3 for n in args.sizes):
        parser.error('positive repeats and sizes of 1+3k (k >= 1) required')
    print(f'Python {sys.version.split()[0]}; median of {args.repeats} calls')
    print('nodes,edges,log_ms,path_ms,ancestors_ms,correctness')
    for count in args.sizes:
        repo, start, end, expected = build_graph(count)
        verify(repo, start, end, expected)
        nodes = repo.commits
        edges = sum(len(node.parents) for node in nodes.values())
        log_ms = measure(lambda: parent_first(nodes), args.repeats)
        path_ms = measure(lambda: shortest_path(nodes, start, end), args.repeats)
        ancestor_ms = measure(lambda: ancestors(nodes, end), args.repeats)
        print(f'{count},{edges},{log_ms:.6f},{path_ms:.6f},{ancestor_ms:.6f},PASS')


if __name__ == '__main__':
    main()
