# B5-2 제5장 실습. 그래프 구조와 부모 우선 로그

> Python 3.13.5 독립 시험 9/9 PASS. 전체 CLI·PATH·ANCESTORS 및 사용자 재현 NOT_VERIFIED.

[교안](../chapters/05-graph-and-parent-first-log.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 5.1 — 임시 폴더와 제4장 의존 코드

```bash
python3 --version
work=$(mktemp -d) && cd "$work"
printf 'Practice workspace: %s\n' "$work"
```

Python 3.10 이상을 확인하고 실패 시 중단한다. 실제 Git 기록을 변경하지 않는다. 제4장의 코드 두 파일을 동일하게 준비한다.

```bash
cat > repository.py <<'PY'
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class Commit:
    """Immutable commit metadata; parent references are a tuple of IDs."""
    hash: str
    message: str
    author: str
    timestamp: datetime
    parents: tuple


class Repository:
    """Chapter 3 in-memory storage; CLI, branch operations and indexes follow."""
    def __init__(self, author):
        self._commits = {}
        self._counter = 0
        self.branches = {'main': None}
        self.head = 'main'
        self.author = author

    def _next_hash(self):
        """Generate an unused session ID, not a cryptographic digest."""
        while True:
            self._counter += 1
            candidate = f'c{self._counter:06d}'
            if candidate not in self._commits:
                return candidate

    def get(self, commit_hash):
        """Return the immutable node or raise KeyError for an unknown ID."""
        return self._commits[commit_hash]

    def add_commit(self, message, parents=(), timestamp=None):
        """Append a node referencing only previously stored parents."""
        parent_ids = tuple(parents)
        if len(set(parent_ids)) != len(parent_ids):
            raise ValueError('duplicate parent')
        for parent in parent_ids:
            if parent not in self._commits:
                raise ValueError('unknown parent: ' + parent)
        moment = datetime.now(timezone.utc) if timestamp is None else timestamp
        if moment.tzinfo is None or moment.utcoffset() is None:
            raise ValueError('timezone-aware timestamp required')
        commit_hash = self._next_hash()
        node = Commit(commit_hash, message, self.author,
                      moment.astimezone(timezone.utc), parent_ids)
        self._commits[commit_hash] = node
        return node

    def __len__(self):
        return len(self._commits)
PY
cat > commands.py <<'PY'
import shlex
from repository import Repository


class Commands:
    """In-memory command subset; no real Git files are touched."""
    def __init__(self):
        self.repo = None
        self.by_author = {}
        self.by_keyword = {}

    def execute(self, line):
        try:
            args = shlex.split(line)
        except ValueError:
            return 'Invalid quoting'
        if not args:
            return 'Empty command'
        cmd = args[0].upper()
        if cmd not in ('INIT', 'BRANCH', 'SWITCH', 'COMMIT'):
            return 'Unknown command: ' + cmd
        if len(args) != 2 or not args[1].strip():
            return 'Wrong number of arguments: ' + cmd
        value = args[1]
        if cmd == 'INIT':
            self.repo = Repository(value)
            self.by_author = {}
            self.by_keyword = {}
            return 'Initialized repository.'
        repo = self.repo
        if repo is None:
            return 'Repository not initialized'
        if cmd == 'BRANCH':
            if value in repo.branches:
                return 'Branch already exists: ' + value
            repo.branches[value] = repo.branches[repo.head]
            return 'Created branch: ' + value
        if cmd == 'SWITCH':
            if value not in repo.branches:
                return 'Unknown branch: ' + value
            repo.head = value
            return 'Switched to branch: ' + value
        tip = repo.branches[repo.head]
        node = repo.add_commit(value, () if tip is None else (tip,))
        repo.branches[repo.head] = node.hash
        self.by_author.setdefault(node.author, []).append(node.hash)
        for token in set(node.message.lower().split()):
            self.by_keyword.setdefault(token, []).append(node.hash)
        return f'[{repo.head} {node.hash}] {node.message}'
PY
```

Repository는 부모 유효성과 ID를 관리하고 Commands는 메모리상의 브랜치·커밋·인덱스 상태를 관리한다.

## 실습 5.2 — 위상 정렬과 로그 처리

```bash
cat > graph_log.py <<'PY'
def parent_first(nodes):
    """Kahn traversal over parent -> child edges; input is ID -> Commit."""
    remaining = {key: 0 for key in nodes}
    children = {key: [] for key in nodes}
    for key, node in nodes.items():
        if node.hash != key or len(set(node.parents)) != len(node.parents):
            raise ValueError('invalid node or duplicate parent')
        for parent in node.parents:
            if parent not in nodes:
                raise ValueError('unknown parent: ' + parent)
            children[parent].append(key)
            remaining[key] += 1
    queue = [key for key in nodes if remaining[key] == 0]
    cursor = 0
    result = []
    while cursor < len(queue):
        key = queue[cursor]
        cursor += 1
        result.append(nodes[key])
        for child in children[key]:
            remaining[child] -= 1
            if remaining[child] == 0:
                queue.append(child)
    if len(result) != len(nodes):
        raise ValueError('cycle detected')
    return result


def format_log(nodes):
    """Return all four required fields in parent-first order."""
    return '\n'.join(f'commit {n.hash} ({n.author}, {n.timestamp.isoformat()})\n{n.message}'
                     for n in parent_first(nodes))


def execute_log(commands, line):
    """Chapter 5 adapter; other commands remain in Chapter 4."""
    if line.strip().upper() != 'LOG':
        return commands.execute(line)
    if commands.repo is None:
        return 'Repository not initialized'
    return format_log(commands.repo._commits)
PY
```

remaining은 아직 출력되지 않은 부모 수, children은 부모별 자식 목록이다. queue/cursor는 준비된 노드를 순회하고 format_log는 네 필드를 출력한다. execute_log는 기본 LOG만 처리하고 그 외는 제4장 코드에 전달한다. 실제 제품 소스 구조와 연결은 후속 단계에서 확정한다.

## 실습 5.3 — 시험 작성 및 실행

```bash
cat > test_graph_log.py <<'PY'
import unittest
from datetime import datetime, timezone
from repository import Commit
from commands import Commands
from graph_log import parent_first, format_log, execute_log


class GraphTests(unittest.TestCase):
    def node(self, key, parents=()):
        return Commit(key, 'message ' + key, 'Alice',
                      datetime(2026, 1, 1, tzinfo=timezone.utc), parents)

    def test_empty(self):
        self.assertEqual(parent_first({}), [])
        self.assertEqual(format_log({}), '')

    def test_reversed_input(self):
        nodes = {'C': self.node('C', ('B',)), 'B': self.node('B', ('A',)), 'A': self.node('A')}
        self.assertEqual([n.hash for n in parent_first(nodes)], ['A', 'B', 'C'])

    def test_diamond(self):
        nodes = {'D': self.node('D', ('B', 'C')), 'C': self.node('C', ('A',)),
                 'B': self.node('B', ('A',)), 'A': self.node('A')}
        ids = [n.hash for n in parent_first(nodes)]
        self.assertEqual(len(ids), 4)
        for key, node in nodes.items():
            for parent in node.parents:
                self.assertLess(ids.index(parent), ids.index(key))

    def test_disconnected(self):
        nodes = {k: self.node(k) for k in ('A', 'B')}
        self.assertCountEqual([n.hash for n in parent_first(nodes)], ['A', 'B'])

    def test_cycle(self):
        with self.assertRaisesRegex(ValueError, 'cycle'):
            parent_first({'A': self.node('A', ('B',)), 'B': self.node('B', ('A',))})

    def test_unknown_parent(self):
        with self.assertRaisesRegex(ValueError, 'unknown parent'):
            parent_first({'A': self.node('A', ('X',))})

    def test_duplicate_parent(self):
        with self.assertRaisesRegex(ValueError, 'duplicate parent'):
            parent_first({'A': self.node('A'), 'B': self.node('B', ('A', 'A'))})

    def test_format(self):
        result = format_log({'A': self.node('A')})
        for value in ('A', 'Alice', '2026-01-01T00:00:00+00:00', 'message A'):
            self.assertIn(value, result)

    def test_commands(self):
        c = Commands()
        self.assertEqual(execute_log(c, 'LOG'), 'Repository not initialized')
        for line in ('init Alice', 'commit root', 'branch feature', 'switch feature',
                     'commit left', 'switch main', 'commit right'):
            execute_log(c, line)
        out = execute_log(c, 'log')
        self.assertLess(out.index('c000001'), out.index('c000002'))
        self.assertLess(out.index('c000001'), out.index('c000003'))
PY
python3 -m unittest -v test_graph_log
sha256sum repository.py commands.py graph_log.py test_graph_log.py
```

예상: Ran 9 tests, OK. 시험은 빈 입력·역순·다이아몬드·분리 루트·사이클·없는 부모·중복 부모·4개 필드·제4장 명령 연계를 확인한다. assertLess는 부모 출력 위치가 자식보다 앞서는지 검증한다.

## 실습 5.4 — 분기 명령과 LOG 재현

```bash
python3 - <<'PY'
from commands import Commands
from graph_log import execute_log
c = Commands()
for line in ('INIT Alice', 'COMMIT root', 'BRANCH feature', 'SWITCH feature',
             'COMMIT left', 'SWITCH main', 'COMMIT right'):
    print(execute_log(c, line))
print(execute_log(c, 'LOG'))
PY
```

예상: c000001이 c000002와 c000003보다 먼저 표시된다. 시각은 실행마다 달라진다. 오류 처리 시험은 가상 노드 맵에서만 수행하며 실제 저장소를 훼손하지 않는다.

### 실제 독립 검증 기록

2026-12-12, 별도 컨테이너 Python 3.13.5. python3 -m unittest -v test_min_heap test_graph_log test_auth. 본 모듈 9건 ok, 합산 27건 OK.
- repository.py SHA-256: 3d925fb3eed830725fcd71f56ae47349f416d72af3b3ca22673b9e3b470b2e85
- commands.py SHA-256: d2291674b0e5b5fee6846fd94e416baebdb1fd64c957d2a06601662e5dd92139
- graph_log.py SHA-256: b10a9612f9d0767261bc43c997e2d50f6a0966e9ae2dfe99cced01a01d209a2c
- test_graph_log.py SHA-256: 14d9a5a77d271936b1584ad2247b321bf2b41d1b77395994d9ff8ab331c8e18e

Python 3.10 실제 실행 및 사용자 환경은 미검증. ModuleNotFoundError는 의존 파일을 확인한다. 순환 오류는 부모 목록과 간선 구성을 확인한다. 실제 Git 명령을 초기화하거나 기존 커밋을 변경하지 않는다.

## 실제 사용자 수행 기록

- [ ] 9개 시험 직접 재현 및 출력 보관
- [ ] E03/E13에 대해 코드와 실행 근거 설명
- [ ] 실행 환경·날짜·Git 커밋·출력: 미기록
- [ ] 사용자 숙달 및 전체 프로그램: NOT_VERIFIED

실습 종료 후 원래 저장소로 이동하고 본인이 만든 임시 폴더만 정리한다.
