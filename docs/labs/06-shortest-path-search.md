# B5-2 제6장 실습. 최단 경로 탐색

> Python 3.13.5 독립 시험 10/10 PASS. 최종 CLI·사용자 직접 재현 NOT_VERIFIED.

[교안](../chapters/06-shortest-path-search.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 6.1 — 독립 환경

```bash
python3 --version
work=$(mktemp -d) && cd "$work"
printf 'Practice workspace: %s\n' "$work"
```

Python 3.10 이상을 확인한다. 새 임시 폴더에서 가상 그래프를 사용한다. 실제 Git 브랜치 및 커밋을 수정하지 않는다.

## 실습 6.2 — BFS 및 전체 경로 문자열 비교

```bash
cat > path_search.py <<'PY'
import shlex


def shortest_path(nodes, start, end):
    """Return full arrow-joined path or None. Nodes map IDs to parent IDs."""
    if start not in nodes or end not in nodes:
        raise KeyError(start if start not in nodes else end)
    adj = {key: [] for key in nodes}
    for child, parents in nodes.items():
        for parent in parents:
            if parent not in nodes:
                raise ValueError('unknown parent')
            adj[child].append(parent)
            adj[parent].append(child)
    dist = {end: 0}
    best = {end: end}
    queue = [end]
    cursor = 0
    while cursor < len(queue):
        node = queue[cursor]
        cursor += 1
        for neighbor in adj[node]:
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)
    if start not in dist:
        return None
    for node in queue[1:]:
        candidate = None
        for neighbor in adj[node]:
            if dist[neighbor] == dist[node] - 1:
                path = node + '->' + best[neighbor]
                if candidate is None or path < candidate:
                    candidate = path
        best[node] = candidate
    return best[start]


def execute_path(nodes, line):
    try:
        args = shlex.split(line)
    except ValueError:
        return 'Invalid quoting'
    if len(args) != 3 or args[0].upper() != 'PATH':
        return 'Wrong number of arguments: PATH'
    try:
        result = shortest_path(nodes, args[1], args[2])
    except KeyError as exc:
        return 'Unknown commit: ' + exc.args[0]
    return 'No path' if result is None else 'Path: ' + result
PY
```

adj는 무방향 인접 목록, dist는 목적지까지 거리, queue/cursor는 BFS, best는 현재 노드부터 목적지까지 최단 사전순 문자열이다. execute_path는 PATH만 처리하는 독립 명령 어댑터다.

## 실습 6.3 — 정상·경계·실패 시험

```bash
cat > test_path_search.py <<'PY'
import unittest
from path_search import shortest_path, execute_path

class PathTests(unittest.TestCase):
    def test_siblings(self):
        n = {'A': (), 'B': ('A',), 'C': ('A',)}
        self.assertEqual(shortest_path(n,'B','C'), 'B->A->C')
    def test_reverse(self):
        self.assertEqual(shortest_path({'A': (), 'B': ('A',)},'A','B'), 'A->B')
    def test_tie(self):
        n = {'S': (), 'C': ('S',), 'B': ('S',), 'T': ('C','B')}
        self.assertEqual(shortest_path(n,'S','T'), 'S->B->T')
    def test_prefix_tie(self):
        n = {'S': (), 'a': ('S',), 'a-': ('S',), 'T': ('a','a-')}
        self.assertEqual(shortest_path(n,'S','T'), 'S->a-->T')
    def test_direct(self):
        n = {'A': (), 'B': ('A',), 'C': ('A','B')}
        self.assertEqual(shortest_path(n,'A','C'), 'A->C')
    def test_same(self):
        self.assertEqual(shortest_path({'A': ()},'A','A'), 'A')
    def test_disconnected(self):
        self.assertEqual(execute_path({'A': (), 'B': ()},'PATH A B'), 'No path')
    def test_unknown(self):
        self.assertEqual(execute_path({'A': ()},'PATH A X'), 'Unknown commit: X')
    def test_bad_parent(self):
        with self.assertRaises(ValueError):
            shortest_path({'A': ('X',)},'A','A')
    def test_parser(self):
        self.assertEqual(execute_path({'A': ()},'path A'), 'Wrong number of arguments: PATH')
PY
python3 -m unittest -v test_path_search
sha256sum path_search.py test_path_search.py
```

시험 10건: 형제·역방향·동률·접두어 동률·직접 연결·동일 노드·단절·미존재 노드·잘못된 부모·인자 오류. 실제 예상 결과와 출력 위치를 비교한다.

## 실습 6.4 — 직접 재현 및 기존 저장소 연결 계획

```bash
python3 - <<'PY'
from path_search import execute_path
nodes = {'A': (), 'C': ('A',), 'B': ('A',), 'D': ('C','B'), 'X': ()}
for line in ('PATH A D', 'PATH B C', 'PATH A A', 'PATH A X', 'PATH A Z'):
    print(line, '=>', execute_path(nodes, line))
PY
```

기대: Path: A->B->D, Path: B->A->C, Path: A, No path, Unknown commit: Z. 실제 제4~5장 Repository를 사용하는 경우 가상 nodes 대신 읽기 전용으로 node.hash: node.parents 맵을 만들고 해당 어댑터를 호출한다. 이번 단위 시험은 이 부모 맵에 대한 시험이며 전체 Commands와 최종 REPL의 통합 시험은 아니다.

### 실제 독립 검증 기록

2026-12-12, 별도 컨테이너 Python 3.13.5, python -m unittest -v test_path_search: 10/10 PASS.
- path_search.py SHA-256: 450ce12636016b212b1c508332773b90b8e973d53adcbdaba20ab44465cbe9ad
- test_path_search.py SHA-256: 3fe1ed4da300b7e7c32e8fe1730ec93e0c7de77da9d40f0d479fc509c84fcc08

Python 3.10 실제 실행, 전체 제품 및 사용자 환경 미검증. 오류 발생 시 실제 ID, 부모 목록, 입력 인자 수를 확인한다.

## 실제 사용자 수행 기록

- [ ] 10개 시험 재현 및 결과 보관
- [ ] E04/E14의 개념·코드·시험 근거 설명
- [ ] 환경·날짜·커밋·출력: 미기록
- [ ] 전체 통합 및 사용자 숙달: NOT_VERIFIED

본인이 만든 임시 폴더만 확인하여 정리한다.
