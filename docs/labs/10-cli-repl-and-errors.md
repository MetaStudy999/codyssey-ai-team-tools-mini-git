# B5-2 제10장 실습. CLI·REPL 및 오류 표준

> Python 3.13.5 CLI 통합 시험 8/8 PASS. 전체 최종 인수와 사용자 직접 수행 NOT_VERIFIED.

[교안](../chapters/10-cli-repl-and-errors.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 10.1 — 새 임시 폴더 및 의존 모듈

```bash
python3 --version
work=$(mktemp -d) && cd "$work"
```

Python 3.10 이상. 실패하면 중단한다. 이전 장의 동일한 일곱 모듈을 아래 새 폴더에 작성한다.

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
```

## 실습 10.2 — 통합 진입점

```bash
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

execute는 명령을 파싱하고 이전 함수로 분기한다. nodes는 현재 부모 맵이며 SEARCH에서는 만들지 않는다. reader/writer를 주입할 수 있어 반복 입력도 시험한다. 실제 Git 명령 실행이나 네트워크는 없다.

## 실습 10.3 — 통합 시험

```bash
cat > test_cli.py <<'PY'
import unittest
from main import MiniGit, repl


class CliTests(unittest.TestCase):
    def setUp(self):
        self.g = MiniGit()
        self.c = self.g.execute

    def graph(self):
        for line in ('init "Alice Kim"','commit "Root"','branch feature',
                     'switch feature','commit "Login login"','switch main','commit "Payment"'):
            self.c(line)

    def test_init(self):
        self.c('INIT "Alice Kim"'); r = self.g.commands.repo
        self.assertEqual((r.head,r.author,r.branches), ('main','Alice Kim',{'main':None}))

    def test_parent_log(self):
        self.graph(); out=self.c('lOg')
        self.assertLess(out.index('c000001'),out.index('c000002'))
        self.assertLess(out.index('c000001'),out.index('c000003'))

    def test_path_ancestors(self):
        self.graph()
        self.assertEqual(self.c('PATH c000002 c000003'),'Path: c000002->c000001->c000003')
        self.assertEqual(self.c('ANCESTORS c000002'),'c000001')

    def test_search(self):
        self.graph()
        self.assertIn('Found 1 commits',self.c('SEARCH LOGIN'))
        self.assertIn('Found 3 commits',self.c('SEARCH --author="Alice Kim"'))
        self.assertEqual(self.c('SEARCH missing'),'Found 0 commits')

    def test_sort(self):
        self.graph()
        for option in ('date','author'):
            self.assertIn('c000003',self.c('LOG --sort-by='+option))
        self.assertEqual(self.c('LOG --sort-by=bad'),'Invalid sort option')

    def test_errors(self):
        self.assertEqual(self.c('LOG'),'Repository not initialized')
        self.graph()
        self.assertEqual(self.c('SWITCH no'),'Unknown branch: no')
        self.assertEqual(self.c('PATH c000001 no'),'Unknown commit: no')
        self.assertEqual(self.c('COMMIT'),'Wrong number of arguments: COMMIT')
        self.assertEqual(self.c('COMMIT "'),'Invalid quoting')
        self.assertEqual(self.c('BAD'),'Unknown command: BAD')

    def test_reset(self):
        self.graph(); self.c('INIT Bob')
        self.assertEqual(self.c('SEARCH login'),'Found 0 commits')
        self.assertEqual(len(self.g.commands.repo),0)

    def test_repl(self):
        lines=iter([' ','INIT A','COMMIT "a b"','QUIT','BAD']); out=[]; prompts=[]
        def read(prompt):
            prompts.append(prompt); return next(lines)
        repl(self.g,read,out.append)
        self.assertEqual(len(out),2)
        self.assertTrue(all(p=='mini-git> ' for p in prompts))
        self.assertIn('a b',out[1])
PY
python3 -m unittest -v test_cli
sha256sum main.py test_cli.py repository.py commands.py graph_log.py path_search.py ancestors.py search_index.py sorting.py
```

2026-12-12 격리 Python 3.13.5 실제 8/8 PASS: INIT, 부모 우선 LOG, PATH/ANCESTORS, 두 SEARCH 옵션, 두 정렬 옵션 연결, 오류, 재초기화, REPL. 단위 시험에서 호출한 명령은 모두 메모리 시뮬레이션이다. 기존 각 알고리즘의 독립 시험은 해당 장에서 확인한다.
- main.py SHA-256: 2d2dfa417be7b014ef1f5b154baac88bb370e6d1ef3c3009355d453e31ae2e06
- test_cli.py SHA-256: d8c512d8f53f0a9a11166a5be15824027526b7518dc93fc5e6bc044fe2922c48

## 실습 10.4 — 전체 명령 직접 재현

```bash
python3 main.py
```

프롬프트에서 다음을 한 줄씩 입력한다.

```text
INIT "Alice Kim"
COMMIT "Root"
BRANCH feature
SWITCH feature
COMMIT "Login login"
SWITCH main
COMMIT "Payment"
LOG
PATH c000002 c000003
ANCESTORS c000002
SEARCH LOGIN
SEARCH --author="Alice Kim"
LOG --sort-by=date
LOG --sort-by=author
SWITCH no
PATH c000001 no
COMMIT
QUIT
```

예상: 루트가 기본 LOG에서 두 자식 앞, PATH는 c000002->c000001->c000003, 조상은 c000001, 키워드 검색 1건/작성자 3건 및 각 오류. 실제 타임스탬프는 실행 때 달라진다. 전체 출력·환경·날짜·커밋을 기록한다. Python 3.10 실제 실행, 모든 경계와 성능, 사용자 숙달은 NOT_VERIFIED.

## 사용자 수행 기록

- [ ] 8개 시험 및 모든 명령 재현
- [ ] E01/E06 설명·근거 확인
- [ ] 실제 결과·환경·날짜·Git 커밋 기록
- [ ] 전체 인수·사용자 숙달 NOT_VERIFIED
