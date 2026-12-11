# B5-2 제12장 실습. 선택 과제: 비교·병합·정렬 성능

> Python 3.13.5 선택 시험 6/6 PASS 및 기존 통합 8/8 PASS 재시험. 사용자 재현 및 최종 인수 NOT_VERIFIED.

[교안](../chapters/12-optional-diff-merge-and-sorting.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 12.1 — 임시 폴더 및 앞 장 모듈

```bash
work=$(mktemp -d) && cd "$work"
python3 --version
```

[제11장 실습](11-integration-and-verification.md)의 8개 모듈과 test_acceptance.py를 동일하게 작성한다. 폴더 이동 실패 시 중단한다. 실제 Git 파일은 변경하지 않는다.

## 실습 12.2 — 선택 기능 구현

```bash
cat > bonus_git.py <<'PY'
import shlex
from pathlib import Path
from main import MiniGit


def compare_lines(left, right):
    """LCS alignment; common, removed and added lines, including duplicates."""
    n, m = len(left), len(right)
    if n > 500 or m > 500:
        raise ValueError('too many lines')
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            dp[i][j] = 1 + dp[i+1][j+1] if left[i] == right[j] else max(dp[i+1][j], dp[i][j+1])
    i = j = 0
    out = []
    while i < n or j < m:
        if i < n and j < m and left[i] == right[j]:
            out.append((' ', left[i])); i += 1; j += 1
        elif i < n and (j == m or dp[i+1][j] >= dp[i][j+1]):
            out.append(('-', left[i])); i += 1
        else:
            out.append(('+', right[j])); j += 1
    return out


def read_lines(path):
    """Bounded UTF-8 text read; caller chooses non-sensitive files."""
    with Path(path).open('rb') as stream:
        raw = stream.read(262145)
    if len(raw) > 262144:
        raise ValueError('file too large')
    return raw.decode('utf-8').splitlines()


def insertion_sort(items, key):
    """Stable manual insertion sort; do not modify input."""
    result = list(items)
    for i in range(1, len(result)):
        value = result[i]; j = i - 1
        while j >= 0 and key(result[j]) > key(value):
            result[j+1] = result[j]; j -= 1
        result[j+1] = value
    return result


class BonusGit(MiniGit):
    """Optional metadata-only merge and local file comparison."""
    def execute(self, line):
        try: args = shlex.split(line)
        except ValueError: return 'Invalid quoting'
        if not args: return super().execute(line)
        cmd = args[0].upper()
        if cmd == 'DIFF':
            if len(args) != 3: return 'Invalid args: DIFF'
            try: return '\n'.join(mark + ' ' + value for mark,value in compare_lines(read_lines(args[1]),read_lines(args[2])))
            except (OSError, UnicodeError, ValueError): return 'Cannot compare files'
        if cmd != 'MERGE': return super().execute(line)
        if len(args) != 2: return 'Invalid args: MERGE'
        c = self.commands; r = c.repo
        if r is None: return 'Repository not initialized'
        target = args[1]
        if target not in r.branches: return 'Unknown branch: ' + target
        left, right = r.branches[r.head], r.branches[target]
        if left is None or right is None or left == right: return 'Merge requires two distinct tips'
        node = r.add_commit('Merge ' + target, (left,right))
        r.branches[r.head] = node.hash
        c.by_author.setdefault(node.author, []).append(node.hash)
        for word in set(node.message.lower().split()):
            c.by_keyword.setdefault(word, []).append(node.hash)
        return f'[{r.head} {node.hash}] {node.message}'
PY
```

dp는 LCS 길이 표, compare_lines는 줄 비교 복원, read_lines는 최대 256KiB 제한, insertion_sort는 직접 삽입 정렬이다. BonusGit은 명령 분기 및 두 부모 생성 후 브랜치와 역색인을 갱신한다. 안전한 실습용 텍스트 파일만 비교한다.

## 실습 12.3 — 시험 및 벤치마크

```bash
cat > test_bonus_git.py <<'PY'
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from bonus_git import BonusGit, compare_lines, insertion_sort
from sorting import merge_sort


class BonusTests(unittest.TestCase):
    def test_diff_duplicates(self):
        self.assertEqual(compare_lines(['a','a','b'],['a','b','c']), [(' ','a'),('-','a'),(' ','b'),('+','c')])
    def test_diff_files(self):
        with TemporaryDirectory() as d:
            a,b=Path(d)/'a.txt',Path(d)/'b.txt'
            a.write_text('a\nb\n'); b.write_text('a\nc\n')
            g=BonusGit(); self.assertEqual(g.execute(f'DIFF "{a}" "{b}"'),'  a\n- b\n+ c')
            self.assertEqual(g.execute(f'DIFF "{a}" "{a}.missing"'),'Cannot compare files')
    def test_diff_limit(self):
        with self.assertRaises(ValueError): compare_lines(['x']*501,[])
    def graph(self):
        g=BonusGit()
        for line in ('INIT Alice','COMMIT root','BRANCH f','SWITCH f','COMMIT left','SWITCH main','COMMIT right'):
            g.execute(line)
        return g
    def test_merge(self):
        g=self.graph(); r=g.commands.repo
        g.execute('MERGE f'); node=r.get(r.branches['main'])
        self.assertEqual(node.parents,('c000003','c000002'))
        self.assertEqual(r.branches['f'],'c000002')
        self.assertIn('Found 1 commits',g.execute('SEARCH merge'))
        self.assertIn('Found 4 commits',g.execute('SEARCH --author=Alice'))
        log=g.execute('LOG'); self.assertLess(log.index('c000003'),log.index(node.hash))
        self.assertLess(log.index('c000002'),log.index(node.hash))
    def test_merge_reject(self):
        g=self.graph()
        for line in ('MERGE main','MERGE missing','MERGE'):
            self.assertNotIn('[main',g.execute(line))
        self.assertEqual(len(g.commands.repo),3)
    def test_sort(self):
        values=[(2,'a'),(1,'b'),(2,'c')]; expected=[(1,'b'),(2,'a'),(2,'c')]
        for fn in (insertion_sort,merge_sort):
            self.assertEqual(fn(values,lambda x:x[0]),expected)
            self.assertEqual(fn([],lambda x:x),[])
            self.assertEqual(fn([3,2,1],lambda x:x),[1,2,3])
        self.assertEqual(values,[(2,'a'),(1,'b'),(2,'c')])
PY
python3 -m unittest -v test_bonus_git test_acceptance
cat > benchmark_bonus.py <<'PY'
from random import Random
from statistics import median
from time import perf_counter
from bonus_git import insertion_sort
from sorting import merge_sort

for n in (100,500,1000):
    rng=Random(42); values=[rng.randrange(10000) for _ in range(n)]
    reference=merge_sort(values,lambda x:x)
    for fn in (insertion_sort,merge_sort):
        samples=[]
        for _ in range(3):
            start=perf_counter(); out=fn(values,lambda x:x); samples.append((perf_counter()-start)*1000)
            assert out==reference
        print(f'n={n} {fn.__name__} median_ms={median(samples):.3f}')
PY
python3 benchmark_bonus.py
sha256sum bonus_git.py test_bonus_git.py benchmark_bonus.py
```

실제 시험(2026-12-12): 선택 6/6 PASS(중복 줄, 파일 비교·누락, 줄 수 제한, 두 부모·인덱스·부모 선후, 잘못된 병합, 두 정렬), 기존 통합 8/8 PASS 재시험. 실제 벤치마크(ms):

```text
n=100 insertion_sort median_ms=0.233
n=100 merge_sort median_ms=0.101
n=500 insertion_sort median_ms=6.328
n=500 merge_sort median_ms=0.777
n=1000 insertion_sort median_ms=26.510
n=1000 merge_sort median_ms=1.533
```

- bonus_git.py SHA-256: 0c8478d5fbf0a970b669adde9dbbaf8e83911de2769d22af3ca56a62009b2cd6
- test_bonus_git.py SHA-256: 333ef7f6c4a5b10fac7cca6bc1a152d6fdb5a1b9f280b4900bf69d4328273561
- benchmark_bonus.py SHA-256: ff48860e4a1679144217c9d68d9b41ddeecee7d9912cd0f61aca181e0f9022f4

## 실습 12.4 — 수동 재현 및 선택 범위

```bash
printf 'a\nb\n' > a.txt
printf 'a\nc\n' > b.txt
python3 - <<'PY'
from main import repl
from bonus_git import BonusGit
repl(BonusGit())
PY
```

새 프롬프트에서 DIFF a.txt b.txt, INIT Alice, COMMIT root, BRANCH f, SWITCH f, COMMIT left, SWITCH main, COMMIT right, MERGE f, LOG, SEARCH merge, QUIT 순서로 재현한다. 기대 결과와 실제 수동 출력은 구분한다. 선택 기능이 포함된 실행은 기존 main.py 단독 실행과 별도이다.

## 사용자 수행 기록

- [ ] 선택 시험과 기존 회귀 시험 재현
- [ ] 두 부모 및 역색인 근거 설명
- [ ] 성능 실측 조건과 복잡도 비교
- [ ] 실제 사용자 환경·최소 Python 3.10·숙달 NOT_VERIFIED
