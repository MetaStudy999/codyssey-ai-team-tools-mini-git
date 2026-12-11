# B5-2 제7장 실습. 조상 커밋 탐색

> Python 3.13.5 독립 시험 10/10 PASS. 전체 CLI 및 사용자 환경 NOT_VERIFIED.

[교안](../chapters/07-ancestor-search.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 7.1 — 새 임시 폴더

```bash
python3 --version
work=$(mktemp -d) && cd "$work"
```

Python 3.10 이상을 확인한다. 폴더 이동 실패 시 중단한다. 실제 Git 기록을 변경하지 않는다.

## 실습 7.2 — 반복형 DFS 구현

```bash
cat > ancestors.py <<'PY'
import shlex


def ancestors(nodes, start):
    """Visit only parent edges; omit start and visit each ancestor once."""
    if start not in nodes:
        raise KeyError(start)
    seen = {start}
    stack = [start]
    result = []
    while stack:
        current = stack.pop()
        for parent in nodes[current]:
            if parent not in nodes:
                raise ValueError('unknown parent: ' + parent)
            if parent not in seen:
                seen.add(parent)
                result.append(parent)
                stack.append(parent)
    return result


def execute_ancestors(nodes, line):
    try:
        args = shlex.split(line)
    except ValueError:
        return 'Invalid quoting'
    if len(args) != 2 or args[0].upper() != 'ANCESTORS':
        return 'Wrong number of arguments: ANCESTORS'
    try:
        result = ancestors(nodes, args[1])
    except KeyError as exc:
        return 'Unknown commit: ' + exc.args[0]
    return '\n'.join(result) if result else '(no ancestors)'
PY
```

shlex는 명령 인자를 분리한다. stack.pop은 마지막 노드를 꺼낸다. seen은 중복 탐색을 막는다. 부모가 없는 ID 또는 잘못된 참조를 구분한다. 명령 어댑터는 현재 장의 독립 예제이며 전체 REPL은 아니다.

## 실습 7.3 — 정상·경계·실패 시험

```bash
cat > test_ancestors.py <<'PY'
import unittest
from ancestors import ancestors, execute_ancestors


class AncestorTests(unittest.TestCase):
    def test_root(self):
        self.assertEqual(ancestors({'A': ()}, 'A'), [])
    def test_chain(self):
        self.assertEqual(ancestors({'A': (), 'B': ('A',), 'C': ('B',)}, 'C'), ['B', 'A'])
    def test_diamond(self):
        n = {'A': (), 'B': ('A',), 'C': ('A',), 'D': ('B', 'C')}
        self.assertCountEqual(ancestors(n, 'D'), ['A', 'B', 'C'])
    def test_sibling_excluded(self):
        n = {'A': (), 'B': ('A',), 'C': ('A',)}
        self.assertEqual(ancestors(n, 'B'), ['A'])
    def test_disconnected(self):
        self.assertEqual(ancestors({'A': (), 'B': (), 'C': ('A',)}, 'C'), ['A'])
    def test_unknown(self):
        self.assertEqual(execute_ancestors({'A': ()}, 'ANCESTORS X'), 'Unknown commit: X')
    def test_bad_parent(self):
        with self.assertRaises(ValueError):
            ancestors({'A': ('X',)}, 'A')
    def test_cycle_terminates(self):
        self.assertEqual(ancestors({'A': ('B',), 'B': ('A',)}, 'A'), ['B'])
    def test_deep(self):
        n = {'0': ()}
        for i in range(1, 1500):
            n[str(i)] = (str(i-1),)
        self.assertEqual(len(ancestors(n, '1499')), 1499)
    def test_parser(self):
        self.assertEqual(execute_ancestors({'A': ()}, 'ANCESTORS'), 'Wrong number of arguments: ANCESTORS')
PY
python3 -m unittest -v test_ancestors
sha256sum ancestors.py test_ancestors.py
```

10건: 루트, 연속 이력, 다중 부모, 형제 제외, 단절, 없는 ID, 잘못된 부모, 순환 종료, 1500개 노드의 깊은 이력, 인자 오류. 예상 Ran 10 tests, OK.

## 실습 7.4 — 재현과 기존 모듈 연계 계획

```bash
python3 - <<'PY'
from ancestors import execute_ancestors
nodes = {'A': (), 'B': ('A',), 'C': ('A',), 'D': ('B','C')}
print(execute_ancestors(nodes, 'ANCESTORS D'))
print(execute_ancestors(nodes, 'ANCESTORS A'))
PY
```

기대: D의 A/B/C가 한 번씩 출력되고 A는 (no ancestors). 순서는 필수 조건이 아니다. 실제 Repository를 연결할 때 제4~6장과 같은 ID→부모 목록을 읽어 만들고 명령 어댑터에 전달한다. 기존 커밋을 수정하지 않는다.

### 실제 독립 검증 기록

2026-12-12, 격리 컨테이너 Python 3.13.5, python -m unittest -v test_ancestors: 10/10 PASS.
- ancestors.py SHA-256: 4333c19e33028872b018d563684a19488d836b9ca2bb92b11195034b8cec2f8e
- test_ancestors.py SHA-256: 7be7a6da3c2920620214e7055b64d23f94772f5a09579e704b3c045ba26b372d

Python 3.10 실제 실행, 전체 CLI 및 사용자 숙달 미검증. 오류 발생 시 ID, 부모 목록, 방문 시점 및 스택 상태를 확인한다.

## 사용자 수행 기록

- [ ] 10개 시험 직접 재현 및 출력 보관
- [ ] E05/E10/E18 설명 및 방향 비교
- [ ] 환경·날짜·커밋·출력 기록
- [ ] 전체 통합과 사용자 숙달: NOT_VERIFIED
