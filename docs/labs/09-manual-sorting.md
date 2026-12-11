# B5-2 제9장 실습. 정렬 알고리즘 직접 구현

> Python 3.13.5 독립 시험 10/10 PASS. 전체 CLI·사용자 재현 NOT_VERIFIED.

[교안](../chapters/09-manual-sorting.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 9.1 — 환경 및 이전 저장소 모듈

```bash
python3 --version
work=$(mktemp -d) && cd "$work"
```

Python 3.10 이상 필요. 새 폴더에서 제8장과 동일한 Repository를 준비한다.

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

## 실습 9.2 — 병합 정렬과 옵션 LOG

```bash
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

key는 비교값 함수, merge_sort는 새 배열을 반환한다. 원본 배열은 변경하지 않는다. sort_log는 정렬 옵션만 처리하는 독립 어댑터이다. 제10장에서 이전 명령들과 연결한다.

## 실습 9.3 — 정상·경계·오류 시험

```bash
cat > test_sorting.py <<'PY'
import unittest
from datetime import datetime, timezone, timedelta
from repository import Repository
from sorting import merge_sort, sort_log


class SortTests(unittest.TestCase):
    def test_empty(self): self.assertEqual(merge_sort([], lambda x:x), [])
    def test_single(self): self.assertEqual(merge_sort([1], lambda x:x), [1])
    def test_reverse(self): self.assertEqual(merge_sort([4,3,2,1], lambda x:x), [1,2,3,4])
    def test_stable(self): self.assertEqual(merge_sort([(2,'a'),(1,'x'),(2,'b')], lambda x:x[0]), [(1,'x'),(2,'a'),(2,'b')])
    def test_input_unchanged(self):
        a=[3,1,2]; merge_sort(a,lambda x:x); self.assertEqual(a,[3,1,2])
    def repo(self):
        r=Repository('Zoe'); t=datetime(2026,1,1,tzinfo=timezone.utc)
        a=r.add_commit('root',timestamp=t+timedelta(days=1)); r.author='Alice'
        b=r.add_commit('child',(a.hash,),timestamp=t)
        return r,a,b
    def test_date(self):
        r,a,b=self.repo(); out=sort_log(r,'LOG --sort-by=date'); self.assertLess(out.index(b.hash),out.index(a.hash))
    def test_author(self):
        r,a,b=self.repo(); out=sort_log(r,'LOG --sort-by=author'); self.assertLess(out.index(b.hash),out.index(a.hash)); self.assertIn('child',out)
    def test_invalid(self): self.assertEqual(sort_log(None,'LOG --sort-by=bad'),'Invalid sort option')
    def test_no_repo(self): self.assertEqual(sort_log(None,'LOG --sort-by=date'),'Repository not initialized')
    def test_large(self): self.assertEqual(merge_sort(list(range(999,-1,-1)),lambda x:x),list(range(1000)))
PY
python3 -m unittest -v test_sorting
sha256sum repository.py sorting.py test_sorting.py
```

2026-12-12 격리 Python 3.13.5에서 10/10 PASS: 빈 배열, 단일 원소, 역순, 동률 안정성, 원본 보존, 날짜·작성자, 잘못된 옵션, 초기화 전 상태, 1000개 역순 자료. 부모보다 이른 가상 타임스탬프를 사용해 옵션과 기본 LOG의 차이를 검사한다. 이는 실제 Git 이력이 아니다.
- repository.py SHA-256: 3d925fb3eed830725fcd71f56ae47349f416d72af3b3ca22673b9e3b470b2e85
- sorting.py SHA-256: 74d6b23a192c331154cfd9750e745ad127d2c855db9f6d62b7190bd8d3349357
- test_sorting.py SHA-256: c105c539a3b152df6412d32e2db6716072faa0d6384805b07c4c7656c9f342a2

## 실습 9.4 — 직접 재현 및 분석

```bash
python3 - <<'PY'
from sorting import merge_sort
print(merge_sort([(2,'A'),(1,'X'),(2,'B')],lambda item:item[0]))
PY
```

예상: [(1,'X'),(2,'A'),(2,'B')]. 실제 시험 출력, 시간·공간 복잡도, 동률 기준, 기본 LOG와 옵션 차이를 설명한다. 실제 대규모 성능 수치와 Python 3.10 최소 버전, 전체 CLI는 미검증이다.

## 사용자 수행 기록

- [ ] 시험 10개 및 동률 예제 직접 재현
- [ ] E06/E15/E17/E19 설명 및 근거
- [ ] 환경·날짜·커밋·출력 기록
- [ ] 전체 통합·사용자 숙달: NOT_VERIFIED
