# B5-2 제3장 실습. 커밋 노드와 저장소 자료구조

> 독립 구현 예제 9/9 PASS(격리 Python 3.13.5). 실제 사용자 환경 및 CLI 통합은 NOT_VERIFIED.

[교안](../chapters/03-commit-node-and-repository.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md) · [추적표](../evaluation/traceability.md)

**준비:** Python 3.10 이상, Bash, Git. 기존 저장소의 실제 Git 기록을 수정하지 않고 새 임시 작업 폴더에서 실습한다.

## 실습 3.1 — 임시 환경

```bash
python3 --version
work=$(mktemp -d)
printf 'Practice workspace: %s\n' "$work"
cd "$work"
```

mktemp -d는 고유 디렉터리를 생성한다. cd 실패 시 중지한다.

## 실습 3.2 — 커밋 노드와 저장소 구현

아래 코드를 복사하면 독립 모듈 repository.py를 만든다. 이미 파일이 존재하는 작업 폴더에는 덮어쓰지 않는다.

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

코드 설명: dataclass는 커밋 필드를 정의한다. frozen=True와 tuple은 정상 API 사용 중 메타데이터·부모 참조 변경을 막는다. _commits는 ID 기반 조회 저장소, _counter는 세션 내 고유 ID 생성에 사용된다. add_commit은 부모 유효성 및 시간대를 검사한 뒤 노드를 추가한다. branches/head/author는 저장소와 분리된 상태다. 명령 파서 및 브랜치 이동/갱신은 이 장에서 구현하지 않는다.

## 실습 3.3 — 단위 시험 작성

```bash
cat > test_repository.py <<'PY'
import unittest
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone
from repository import Repository


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        self.repo = Repository('Alice')
        self.moment = datetime(2026, 1, 1, tzinfo=timezone.utc)

    def add(self, message, parents=()):
        return self.repo.add_commit(message, parents, self.moment)

    def test_initial_state(self):
        self.assertEqual(self.repo.branches, {'main': None})
        self.assertEqual(self.repo.head, 'main')
        self.assertEqual(self.repo.author, 'Alice')
        self.assertEqual(len(self.repo), 0)

    def test_root_fields(self):
        a = self.add('initial')
        self.assertEqual((a.hash, a.message, a.author, a.timestamp, a.parents),
                         ('c000001', 'initial', 'Alice', self.moment, ()))
        self.assertIs(self.repo.get(a.hash), a)

    def test_unique(self):
        nodes = [self.add('same') for _ in range(100)]
        self.assertEqual(len({node.hash for node in nodes}), 100)

    def test_multiple_parents(self):
        a = self.add('root')
        b = self.add('left', (a.hash,))
        c = self.add('right', (a.hash,))
        d = self.add('join fixture', (b.hash, c.hash))
        self.assertEqual(d.parents, (b.hash, c.hash))
        self.assertTrue(all(self.repo.get(p) is not None for p in d.parents))

    def test_unknown_and_self_reference(self):
        with self.assertRaises(ValueError):
            self.add('bad', ('unknown',))
        with self.assertRaises(ValueError):
            self.add('self', ('c000001',))
        self.assertEqual(len(self.repo), 0)

    def test_duplicate_parent(self):
        a = self.add('root')
        with self.assertRaises(ValueError):
            self.add('bad', (a.hash, a.hash))
        self.assertEqual(len(self.repo), 1)

    def test_immutable_parents(self):
        a = self.add('root')
        parents = [a.hash]
        b = self.add('child', parents)
        parents.append('other')
        self.assertEqual(b.parents, (a.hash,))
        with self.assertRaises(FrozenInstanceError):
            b.parents = (b.hash,)

    def test_naive_timestamp(self):
        with self.assertRaises(ValueError):
            self.repo.add_commit('bad', timestamp=datetime(2026, 1, 1))
        self.assertEqual(len(self.repo), 0)

    def test_branch_separation(self):
        a = self.add('storage only')
        self.assertIs(self.repo.get(a.hash), a)
        self.assertIsNone(self.repo.branches['main'])


if __name__ == '__main__':
    unittest.main()
PY
```

고정된 UTC 시각을 사용해 재현성을 높인다. set은 중복 ID/부모 검사용 기본 자료형이며 이 미션에서 허용된다. assertRaises는 잘못된 입력이 예외를 발생시키는지 검증한다. 이 시험은 실제 GitHub 커밋을 만들지 않는다.

## 실습 3.4 — 실행 및 불변 조건 설명

```bash
python3 -m unittest -v test_repository
sha256sum repository.py test_repository.py
```

예상: Ran 9 tests 및 OK.

| 시험 | 성공 기준 |
|---|---|
| initial_state | main, HEAD, 사용자, 빈 저장소 |
| root_fields | 5개 필드와 조회 일치 |
| unique | 100개 고유 ID |
| multiple_parents | 2부모 노드의 참조 존재 |
| unknown_and_self_reference | 존재하지 않는/자기 후보 부모 거부 |
| duplicate_parent | 중복 부모 거부 |
| immutable_parents | 외부 목록 수정·필드 변경 방지 |
| naive_timestamp | 시간대 없는 시각 거부 |
| branch_separation | 노드 저장과 브랜치 참조 분리 |

DAG 검토: 기존 노드만 부모가 될 수 있으므로 새 노드에서 부모 방향으로 이동하면 항상 이전 생성 단계로 향한다. 일반적인 API 사용 중 부모는 불변이다. 따라서 순환이 발생하지 않는다. 이 증명은 append-only(추가 전용) 설계에 해당한다.

### 독립 예제 검증 기록

- 2026-12-12, 별도 컨테이너 Python 3.13.5.
- 명령: python3 -m unittest -v test_linked_list test_repository (두 미션 독립 시험 합산).
- 실제 결과: 본 미션 9개 시험 모두 ok, 합산 19개 시험 OK.
- SHA-256: repository.py 3d925fb3eed830725fcd71f56ae47349f416d72af3b3ca22673b9e3b470b2e85
- SHA-256: test_repository.py 5081d96c119cc662872ff8595a140f58c48b9603988f109a8fe5e5414ca9e28e
- Python 3.10 실제 실행, 사용자 환경 및 명령/검색/그래프 통합은 미검증이다.

오류 대응: ModuleNotFoundError는 파일 위치를 확인한다. unknown parent는 부모를 먼저 추가한다. 시간대 오류는 timezone.utc를 포함한 datetime을 사용한다. 이전 테스트에서 생성된 ID를 다른 저장소 인스턴스에서 그대로 사용하지 않는다.

## 실제 사용자 수행 기록

- [ ] 9개 시험을 직접 실행하고 결과를 보관한다.
- [ ] 5개 필드·카운터 유일성·부모 불변 조건을 설명한다.
- [ ] E07/E08/E12/E20의 답변을 실제 코드와 연결한다.

| 항목 | 값 |
|---|---|
| 사용자 실행 환경·날짜·Git 커밋 | 미기록 |
| 사용자 명령·실제 출력 | 미실행 |
| 사용자 숙달 및 CLI 통합 | NOT_VERIFIED |

실습 후 원래 저장소 폴더로 이동하고 본인이 만든 임시 폴더를 확인 후 정리한다.
