# B5-2 제8장 실습. 역색인 기반 검색

> Python 3.13.5 독립 시험 10/10 PASS. 전체 CLI 및 사용자 환경 NOT_VERIFIED.

[교안](../chapters/08-inverted-index-search.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 8.1 — 새 임시 폴더

```bash
python3 --version
work=$(mktemp -d) && cd "$work"
```

Python 3.10 이상. 제4장의 두 모듈을 그대로 준비한다. 기존 Git 파일을 변경하지 않는다.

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

## 실습 8.2 — 검색 어댑터

```bash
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
```

query.lower는 키워드 정규화, by_author.get과 by_keyword.get은 후보 ID 조회, repo.get은 해당 커밋 접근이다. list comprehension은 후보 메시지의 출력 목록을 만든다. 작성자 검색은 정확 일치이다.

## 실습 8.3 — 단위 시험

```bash
cat > test_search_index.py <<'PY'
import unittest
from commands import Commands
from search_index import search

class SearchTests(unittest.TestCase):
    def setUp(self):
        self.c = Commands(); self.c.execute('INIT "Alice Smith"')
    def add(self, message):
        self.c.execute('COMMIT "'+message+'"')
    def test_case(self):
        self.add('Login feature'); self.assertIn('c000001', search(self.c,'SEARCH LOGIN'))
    def test_duplicate(self):
        self.add('login login'); self.assertEqual(search(self.c,'SEARCH login').count('c000001'),1)
    def test_exact_token(self):
        self.add('login,'); self.assertEqual(search(self.c,'SEARCH login'),'Found 0 commits')
        self.assertIn('c000001',search(self.c,'SEARCH login,'))
    def test_author(self):
        self.add('root'); self.assertIn('c000001',search(self.c,'SEARCH --author="Alice Smith"'))
    def test_multiple_author(self):
        self.add('root'); self.c.repo.author='Bob'; self.add('child')
        self.assertIn('c000002',search(self.c,'SEARCH --author=Bob'))
        self.assertNotIn('c000001',search(self.c,'SEARCH --author=Bob'))
    def test_missing(self):
        self.assertEqual(search(self.c,'SEARCH nope'),'Found 0 commits')
    def test_reset(self):
        self.add('old'); self.c.execute('INIT Bob'); self.assertEqual(search(self.c,'SEARCH old'),'Found 0 commits')
    def test_no_full_scan(self):
        for i in range(30): self.add('other '+str(i))
        self.add('needle'); calls=[]; original=self.c.repo.get
        def get(key):
            calls.append(key); return original(key)
        self.c.repo.get=get
        self.assertIn('c000031',search(self.c,'SEARCH needle'))
        self.assertEqual(calls,['c000031'])
    def test_parser(self):
        self.assertIn('Wrong number',search(self.c,'SEARCH'))
        self.assertIn('Wrong number',search(self.c,'SEARCH --author='))
        self.assertEqual(search(self.c,'SEARCH "bad'),'Invalid quoting')
    def test_uninitialized(self):
        self.assertEqual(search(Commands(),'SEARCH x'),'Repository not initialized')
PY
python3 -m unittest -v test_search_index
sha256sum search_index.py test_search_index.py
```

10건: 대소문자, 중복 토큰, 문장부호, 공백 작성자, 다중 작성자, 결과 없음, INIT 초기화, 후보만 조회, 잘못된 인자/따옴표, 미초기화. 다중 작성자 시험은 가상 상태를 주입한 테스트이며 공식 CLI에서 사용자 변경 기능을 구현한 것이 아니다.

## 실습 8.4 — 직접 재현

```bash
python3 - <<'PY'
from commands import Commands
from search_index import search
c = Commands()
for line in ('INIT Alice','COMMIT "Login login"','COMMIT "Payment"'):
    print(c.execute(line))
print(search(c,'SEARCH LOGIN'))
print(search(c,'SEARCH --author=Alice'))
print(search(c,'SEARCH unknown'))
PY
```

기대: login 후보 1개, Alice 후보 2개, unknown 후보 0개. 실제 최종 REPL 연결은 후속 장에서 수행한다.

### 실제 독립 검증 기록

2026-12-12, 격리 컨테이너 Python 3.13.5. python -m unittest -v test_ttl_engine test_search_index test_async_provider: 본 모듈 10/10 PASS, 합산 31/31 PASS.
- repository.py SHA-256: 3d925fb3eed830725fcd71f56ae47349f416d72af3b3ca22673b9e3b470b2e85
- commands.py SHA-256: d2291674b0e5b5fee6846fd94e416baebdb1fd64c957d2a06601662e5dd92139
- search_index.py SHA-256: e362dec4e32ee5dadc48ce61d30026d851915d5524f3b424ed43b8b283797220
- test_search_index.py SHA-256: aaa6b7d7cc66bcdcb1801d0c18ebd91d47ca85db78dcad4c7daa9af1d5415feb

Python 3.10 실제 실행, 전체 CLI, 대규모 성능 및 사용자 재현은 미검증. 검색 누락 시 COMMIT 갱신 시점과 토큰 정규화, INIT 상태를 확인한다.

## 사용자 수행 기록

- [ ] 10개 시험 직접 실행
- [ ] E06/E09/E16 설명·근거·재현
- [ ] 환경·날짜·커밋·출력 기록
- [ ] 사용자 숙달 및 전체 통합: NOT_VERIFIED
