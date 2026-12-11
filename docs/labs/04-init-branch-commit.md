# B5-2 제4장 실습. 초기화·브랜치·커밋 명령 구현

> Python 3.13.5 독립 시험 9/9 PASS. 실제 사용자 환경 및 전체 Mini Git NOT_VERIFIED.

[교안](../chapters/04-init-branch-commit.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 4.1 — 임시 폴더 및 제3장 코드 준비

```bash
python3 --version
work=$(mktemp -d)
printf 'Practice workspace: %s\n' "$work"
cd "$work"
```

기존 소스와 실제 Git 브랜치를 변경하지 않는다. 제3장과 동일한 Repository를 다음 블록으로 재현한다. 새 임시 폴더에서만 실행한다.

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
```

## 실습 4.2 — 명령 처리와 역색인 구현

```bash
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

shlex.split은 따옴표 처리, upper는 명령명 정규화, setdefault는 없는 인덱스에 빈 목록을 생성, append는 커밋 ID를 추가한다. 제3장 코드가 부모 유효성 및 노드 불변 조건을 유지한다. 실제 Git 명령이 아니며 커밋 파일 추적이나 네트워크를 사용하지 않는다.

## 실습 4.3 — 시험 작성 및 실행

```bash
cat > test_commands.py <<'PY'
import unittest
from commands import Commands


class CommandTests(unittest.TestCase):
    def setUp(self):
        self.c = Commands()
        self.c.execute('init "Alice Smith"')

    def test_init(self):
        self.assertEqual(self.c.repo.author, 'Alice Smith')
        self.assertEqual(self.c.repo.head, 'main')
        self.assertIsNone(self.c.repo.branches['main'])

    def test_root(self):
        self.c.execute('commit "Initial commit"')
        node = self.c.repo.get('c000001')
        self.assertEqual(node.parents, ())
        self.assertEqual(self.c.repo.branches['main'], node.hash)

    def test_branch(self):
        self.c.execute('commit root')
        self.c.execute('branch feature')
        self.assertEqual(self.c.repo.branches['feature'], 'c000001')
        self.assertEqual(self.c.repo.head, 'main')
        self.c.execute('switch feature')
        self.c.execute('commit feature')
        self.c.execute('switch main')
        self.c.execute('commit main')
        self.assertEqual(self.c.repo.get('c000002').parents, ('c000001',))
        self.assertEqual(self.c.repo.get('c000003').parents, ('c000001',))
        self.assertEqual(self.c.repo.branches, {'main': 'c000003', 'feature': 'c000002'})

    def test_indexes(self):
        self.c.execute('COMMIT "Login login API"')
        self.assertEqual(self.c.by_keyword['login'], ['c000001'])
        self.assertEqual(self.c.by_keyword['api'], ['c000001'])
        self.assertEqual(self.c.by_author['Alice Smith'], ['c000001'])

    def test_unknown_branch(self):
        self.assertEqual(self.c.execute('switch missing'), 'Unknown branch: missing')
        self.assertEqual(self.c.repo.head, 'main')

    def test_duplicate_branch(self):
        self.assertEqual(self.c.execute('branch main'), 'Branch already exists: main')
        self.assertEqual(len(self.c.repo.branches), 1)

    def test_parser(self):
        self.assertEqual(self.c.execute('commit'), 'Wrong number of arguments: COMMIT')
        self.assertEqual(self.c.execute('commit "bad'), 'Invalid quoting')
        self.assertEqual(self.c.execute('nope'), 'Unknown command: NOPE')
        self.assertEqual(len(self.c.repo), 0)

    def test_uninitialized(self):
        self.assertEqual(Commands().execute('commit hi'), 'Repository not initialized')

    def test_reset(self):
        self.c.execute('commit old')
        self.c.execute('init Bob')
        self.assertEqual(len(self.c.repo), 0)
        self.assertEqual(self.c.by_keyword, {})
        self.assertEqual(self.c.by_author, {})


if __name__ == '__main__':
    unittest.main()
PY
python3 -m unittest -v test_commands
sha256sum repository.py commands.py test_commands.py
```

예상: Ran 9 tests, OK. 분기·부모·두 인덱스·오류 후 상태·INIT 재초기화를 검증한다.

## 실습 4.4 — 명령 재현

```bash
python3 - <<'PY'
from commands import Commands
c = Commands()
for line in ('INIT Alice', 'COMMIT root', 'BRANCH feature',
             'SWITCH feature', 'COMMIT "Login login"',
             'SWITCH main', 'COMMIT "Add payment"'):
    print(line, '=>', c.execute(line))
print(c.repo.branches)
print(c.by_keyword)
PY
```

예상: main=c000003, feature=c000002; 두 분기 커밋은 c000001을 부모로 가진다. 키워드 login에는 c000002가 한 번만 저장된다. 딕셔너리 출력 순서는 평가 필수 조건이 아니다.

### 실제 독립 검증 기록

2026-12-12, 별도 컨테이너 Python 3.13.5, python3 -m unittest -v test_hash_map test_commands test_chat_store. 본 명령 모듈 9건 ok, 합산 25건 OK.
- repository.py SHA-256: 3d925fb3eed830725fcd71f56ae47349f416d72af3b3ca22673b9e3b470b2e85
- commands.py SHA-256: d2291674b0e5b5fee6846fd94e416baebdb1fd64c957d2a06601662e5dd92139
- test_commands.py SHA-256: d90448d6a1a04c14d7eddceb45154d2fac6166016e209694f41b1db45757e5cc

Python 3.10 환경, 사용자 재현, 전체 CLI·그래프·검색은 아직 미검증. 실제 사용자 환경 출력과 Git 커밋을 별도로 기록한다. ModuleNotFoundError는 파일 위치를 확인하고, 잘못된 브랜치/따옴표는 입력을 수정한다. 실제 Git 저장소를 초기화하지 않는다.

## 실제 사용자 수행 기록

- [ ] 9개 독립 시험을 직접 실행.
- [ ] E01/E02/E07/E09를 코드와 연결하여 설명.
- [ ] 실행 날짜·환경·커밋·출력·실패 및 조치 기록: 미기록.
- [ ] 사용자 숙달 및 전체 미션 통합: NOT_VERIFIED.

원래 저장소 폴더로 이동하고 본인이 만든 임시 폴더만 정리한다.
