# B5-2 제11장 실습. 통합 실습 및 검증

> Python 3.13.5 격리 통합 시험 8/8 PASS, 100/1000개 커밋 실측. Python 3.10 실제 호환성과 사용자 재현 NOT_VERIFIED.

[교안](../chapters/11-integration-and-verification.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 11.1 — 새 임시 폴더와 제10장 모듈

```bash
python3 --version
work=$(mktemp -d) && cd "$work"
```

Python 3.10 이상 필요. 실패 시 중단한다. 제10장과 동일한 8개 모듈을 새 폴더에 준비한다.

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
cat > search_index.py <<'PY'
import shlex


def search(commands, line):
    """Read only indexed IDs from Chapter 4 Commands, not all commits."""
    try:
        args = shlex.split(line)
    except ValueError:
        return 'Invalid quoting'
    if len(args) != 2 or args[0].upper() != 'SEARCH' or not args[1].strip():
        return 'Wrong number of arguments: SEARCH'
    if commands.repo is None:
        return 'Repository not initialized'
    query = args[1]
    if query.startswith('--author='):
        author = query[len('--author='):]
        if not author.strip():
            return 'Wrong number of arguments: SEARCH'
        ids = commands.by_author.get(author, [])
    else:
        ids = commands.by_keyword.get(query.lower(), [])
    if not ids:
        return 'Found 0 commits'
    return '\n'.join([f'Found {len(ids)} commits:'] +
                     [f'{key}: {commands.repo.get(key).message}' for key in ids])
PY
cat > sorting.py <<'PY'
import shlex


def merge_sort(items, key):
    """Stable merge sort; returns a new list, leaving input unchanged."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left, right = merge_sort(items[:mid], key), merge_sort(items[mid:], key)
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]


def sort_log(repo, line):
    try:
        args = shlex.split(line)
    except ValueError:
        return 'Invalid quoting'
    if len(args) != 2 or args[0].upper() != 'LOG' or args[1] not in ('--sort-by=date', '--sort-by=author'):
        return 'Invalid sort option'
    if repo is None:
        return 'Repository not initialized'
    key = (lambda n: n.timestamp) if args[1].endswith('date') else (lambda n: n.author)
    nodes = merge_sort(list(repo._commits.values()), key)
    return '\n'.join(f'commit {n.hash} ({n.author}, {n.timestamp.isoformat()})\n{n.message}' for n in nodes)
PY
cat > main.py <<'PY'
import shlex
from commands import Commands
from graph_log import format_log
from path_search import execute_path
from ancestors import execute_ancestors
from search_index import search
from sorting import sort_log


class MiniGit:
    """Dispatch previous chapter modules over one in-memory repository."""
    def __init__(self):
        self.commands = Commands()

    def execute(self, line):
        try:
            args = shlex.split(line)
        except ValueError:
            return 'Invalid quoting'
        if not args:
            return 'Empty command'
        cmd = args[0].upper()
        if cmd not in ('LOG','PATH','ANCESTORS','SEARCH'):
            return self.commands.execute(line)
        repo = self.commands.repo
        if repo is None:
            return 'Repository not initialized'
        if cmd == 'SEARCH':
            return search(self.commands, line)
        if cmd == 'LOG':
            return format_log(repo._commits) if len(args) == 1 else sort_log(repo, line)
        nodes = {key: node.parents for key, node in repo._commits.items()}
        return execute_path(nodes, line) if cmd == 'PATH' else execute_ancestors(nodes, line)


def repl(git=None, reader=input, writer=print):
    git = MiniGit() if git is None else git
    while True:
        try:
            line = reader('mini-git> ')
        except (EOFError, KeyboardInterrupt):
            break
        if not line.strip():
            continue
        if line.strip().lower() in ('exit', 'quit'):
            break
        writer(git.execute(line))


if __name__ == '__main__':
    repl()
PY
```

제10장 명령 흐름을 재현한다. 기존 저장소 파일을 수정하지 않는다.

## 실습 11.2 — 재검증 시험

```bash
cat > test_acceptance.py <<'PY'
import ast
import unittest
from pathlib import Path
from main import MiniGit
from repository import Repository
from path_search import shortest_path
from sorting import merge_sort


class Acceptance(unittest.TestCase):
    def setUp(self):
        self.g = MiniGit()
        self.c = self.g.execute
        for line in ('INIT Alice','COMMIT root','BRANCH f','SWITCH f','COMMIT login','SWITCH main','COMMIT payment'):
            self.c(line)

    def test_log(self):
        text=self.c('LOG')
        self.assertLess(text.index('c000001'),text.index('c000002'))
        self.assertLess(text.index('c000001'),text.index('c000003'))

    def test_search_sort(self):
        self.assertIn('Found 1 commits',self.c('SEARCH LOGIN'))
        self.assertIn('Found 3 commits',self.c('SEARCH --author=Alice'))
        for key in ('date','author'): self.assertIn('payment',self.c('LOG --sort-by='+key))

    def test_path_and_ancestor(self):
        self.assertEqual(self.c('PATH c000002 c000003'),'Path: c000002->c000001->c000003')
        self.assertEqual(self.c('ANCESTORS c000003'),'c000001')

    def test_tie_and_disconnected(self):
        n={'S':(), 'a':('S',), 'a-':('S',), 'T':('a','a-'), 'X':()}
        self.assertEqual(shortest_path(n,'S','T'),'S->a-->T')
        self.assertEqual(shortest_path(n,'S','S'),'S')
        self.assertIsNone(shortest_path(n,'S','X'))

    def test_id_collision(self):
        r=Repository('Alice'); a=r.add_commit('first'); r._counter=0
        b=r.add_commit('second',(a.hash,))
        self.assertNotEqual(a.hash,b.hash); self.assertEqual(len(r),2)

    def test_error_preserves_state(self):
        for cmd in ('SWITCH absent','COMMIT','PATH c000001 absent','LOG --sort-by=bad'):
            self.assertTrue(self.c(cmd))
        self.assertEqual(len(self.g.commands.repo),3)
        self.assertEqual(self.g.commands.repo.head,'main')

    def test_stable(self):
        self.assertEqual(merge_sort([(2,'a'),(1,'x'),(2,'b')],lambda v:v[0]),[(1,'x'),(2,'a'),(2,'b')])

    def test_restrictions(self):
        for name in ('repository','commands','graph_log','path_search','ancestors','search_index','sorting','main'):
            for node in ast.walk(ast.parse(Path(name+'.py').read_text())):
                if isinstance(node,ast.Call):
                    self.assertFalse(isinstance(node.func,ast.Name) and node.func.id=='sorted')
                    self.assertFalse(isinstance(node.func,ast.Attribute) and node.func.attr=='sort')
                if isinstance(node,ast.Import):
                    self.assertFalse(any(a.name.split('.')[0] in ('networkx','igraph') for a in node.names))
                if isinstance(node,ast.ImportFrom):
                    self.assertNotIn((node.module or '').split('.')[0],('networkx','igraph'))
PY
python3 -m unittest -v test_acceptance
```

실제 2026-12-12 Python 3.13.5: 8/8 PASS — 부모 우선, 검색/정렬 연결, PATH/조상, 동률/단절/동일 노드, 중복 ID 후보, 오류 후 상태, 안정 정렬, 금지 API 직접 검사. test_error_preserves_state는 오류 메시지 내용이 아니라 비어 있지 않은 출력과 상태 유지 여부를 확인한다. 정확한 메시지는 제10장 시험을 참조한다.

## 실습 11.3 — 제한 사항 검토

AST 검사 및 소스 모듈·문서 문자열을 확인한다. 별칭이나 모든 그래프 라이브러리를 자동으로 검출했다고 판단하지 않는다. 각 필수 명령과 원문 요구 사항을 실제 출력과 대조한다.

## 실습 11.4 — 10배 입력 실측

```bash
cat > benchmark.py <<'PY'
from time import perf_counter
from statistics import median
from main import MiniGit

for n in (100,1000):
    g=MiniGit(); g.execute('INIT Alice')
    for i in range(n): g.execute('COMMIT '+('needle' if i==0 else 'ordinary'))
    for label, command in (('SEARCH','SEARCH needle'),('LOG','LOG'),('PATH',f'PATH c000001 c{n:06d}')):
        times=[]
        for _ in range(3):
            t=perf_counter(); g.execute(command); times.append((perf_counter()-t)*1000)
        print(f'n={n} {label} median_ms={median(times):.3f}')
PY
python3 benchmark.py
sha256sum *.py
```

실제 격리 결과(밀리초, 세 번의 중앙값):

```text
n=100 SEARCH median_ms=0.016
n=100 LOG median_ms=0.174
n=100 PATH median_ms=0.120
n=1000 SEARCH median_ms=0.013
n=1000 LOG median_ms=1.809
n=1000 PATH median_ms=5.271
```

하나의 선형 그래프와 검색 후보 1개 조건이다. 실제 출력 문자열 생성 포함, 화면 출력 제외. 측정 수치는 다시 실행할 때 달라질 수 있다. 세 번 측정만으로 모든 부하에서 성능을 보장하지 않는다.
- test_acceptance.py SHA-256: 47ab25bf17ae9101c128f8a479579c431015ac8fa5ace3ddfb8c04e182c4f2ba
- benchmark.py SHA-256: a23fe3b9899470bc56da2b88a0dd40423d15ff78d70cfd512114e1ed6fc47e71

## 사용자 수행 기록

- [ ] 통합 시험 8개 및 전체 명령 시나리오 재현
- [ ] 실제 코드·출력·날짜·환경·커밋 기록
- [ ] E03~E06/E15~E17/E20 설명·재현
- [ ] 최종 인수 및 숙달: NOT_VERIFIED
