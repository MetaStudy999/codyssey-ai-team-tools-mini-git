# B5-2 제13장 실습. 제출물 및 기술 설명 정리

> Python 3.13.5 격리 환경: 신규 실제 CLI 프로세스 시험 3/3, 기존 회귀 14/14 PASS. 최종 제출·최소 Python 버전·사용자 인수 NOT_VERIFIED.

[교안](../chapters/13-deliverables-and-technical-explanation.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 13.1 — 제출 파일 및 환경 준비

새 임시 폴더에서 [제11장 실습](11-integration-and-verification.md)의 repository.py, commands.py, graph_log.py, path_search.py, ancestors.py, search_index.py, sorting.py, main.py, test_acceptance.py를 그대로 작성한다. [제12장 실습](12-optional-diff-merge-and-sorting.md)의 bonus_git.py, test_bonus_git.py는 선택 회귀 시험용으로 추가한다. 기존 운영 저장소 파일은 변경하지 않는다.

```bash
python3 --version
python3 main.py
```

프롬프트에서 INIT Alice, COMMIT root, BRANCH f, SWITCH f, COMMIT left, SWITCH main, COMMIT right, PATH c000002 c000003, ANCESTORS c000002, SEARCH left, LOG --sort-by=author, QUIT를 한 줄씩 입력한다. 이번 실제 파이프 입력 실행에서 PATH는 Path: c000002->c000001->c000003, ANCESTORS는 c000001, 검색은 Found 1 commits: 및 c000002: left, 종료 코드 0이었다. 타임스탬프는 매 실행마다 다르다.

## 실습 13.2 — 실제 CLI 진입점 시험

```bash
cat > test_submission.py <<'PY'
import subprocess
import sys
import unittest
from pathlib import Path


class SubmissionTests(unittest.TestCase):
    def run_cli(self, lines):
        result = subprocess.run([sys.executable, 'main.py'],
                                cwd=Path(__file__).resolve().parent,
                                input='\n'.join(lines) + '\n', text=True,
                                capture_output=True, timeout=5)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        return result.stdout

    def test_full_flow(self):
        out = self.run_cli(['INIT "Alice Kim"', 'COMMIT root', 'BRANCH f',
                            'SWITCH f', 'COMMIT left', 'SWITCH main', 'COMMIT right',
                            'LOG', 'PATH c000002 c000003', 'ANCESTORS c000002',
                            'SEARCH LEFT', 'SEARCH --author="Alice Kim"',
                            'LOG --sort-by=date', 'LOG --sort-by=author', 'QUIT'])
        for text in ('mini-git>', '[f c000002] left', '[main c000003] right',
                     'Path: c000002->c000001->c000003', 'Found 1 commits:',
                     'Found 3 commits:'):
            self.assertIn(text, out)
        self.assertIn('mini-git> c000001\n', out)

    def test_error_and_exit(self):
        out = self.run_cli(['INIT A', 'SWITCH missing', 'COMMIT', 'BAD',
                            'EXIT', 'COMMIT must-not-run'])
        for text in ('Unknown branch: missing', 'Wrong number of arguments: COMMIT',
                     'Unknown command: BAD'):
            self.assertIn(text, out)
        self.assertNotIn('must-not-run', out)

    def test_eof(self):
        out = self.run_cli(['INIT A', 'COMMIT eof'])
        self.assertIn('[main c000001] eof', out)

PY
python3 -m unittest -v test_submission
python3 -m unittest -v test_acceptance test_bonus_git
sha256sum *.py
```

subprocess.run은 실제 Python 프로세스에 표준 입력을 전달한다. 5초 제한, 종료 코드와 표준 오류 및 출력 일부를 검증한다. 세 시험은 전체 명령 흐름, 잘못된 명령 및 종료 후 실행 방지, EOF(입력 끝)를 확인한다. 전체 흐름 시험은 LOG의 모든 정렬 순서를 검증하는 것은 아니므로 앞 장 시험을 병행한다.

실제 실행(2026-12-12 KST, Python 3.13.5):
- test_submission: Ran 3 tests / OK.
- test_acceptance + test_bonus_git: Ran 14 tests / OK.
- 합계 17/17 PASS. 최소 Python 3.10 자체 시험은 미실시.
- test_submission.py SHA-256: 29f7f70a7d1d7214537ab33086dcb96d91f4572a18ebe52de739742446fffea0
- test_acceptance.py: 47ab25bf17ae9101c128f8a479579c431015ac8fa5ace3ddfb8c04e182c4f2ba
- test_bonus_git.py: 333ef7f6c4a5b10fac7cca6bc1a152d6fdb5a1b9f280b4900bf69d4328273561
- main.py: 2d2dfa417be7b014ef1f5b154baac88bb370e6d1ef3c3009355d453e31ae2e06

## 실습 13.3 — README 작성 양식 및 기술 설명

아래 양식을 실제 제출용 README에 적용한다. 기존 저장소의 공통 README와 확정 목차는 덮어쓰지 않는다.

```markdown
# Mini Git
## 실행 환경
Python 3.10 이상 (실제 시험 버전 및 OS 별도 기록).
## 실행
python main.py
## 지원 명령
INIT, BRANCH, SWITCH, COMMIT, LOG, PATH, ANCESTORS,
SEARCH, SEARCH --author=<name>, LOG --sort-by=date|author, exit/quit
## 구조
Repository / Commands / graph_log / path_search / ancestors /
search_index / sorting / main
## 검증
실제 실행 명령, 결과, 환경, 날짜, 커밋 및 근거 경로.
## 범위 및 한계
메모리 메타데이터, 실제 파일 추적/네트워크 없음.
선택 기능은 별도 모듈과 시험으로 표시.
```

직접 각 핵심 함수의 docstring 또는 주석과 구현이 일치하는지 확인한다. 오류 시 파일 위치, 실행 환경 및 문법을 확인하고 제한 API를 우회하지 않는다.

## 실습 13.4 — 최종 제출 전 체크

- [ ] 실제 main.py 및 의존 모듈, README를 제출 위치에 준비
- [ ] 필수 명령 정상/실패/경계 시나리오 직접 재현
- [ ] E11 문서화 원칙 및 20개 기존 평가 질문의 근거를 설명
- [ ] 성능·복잡도·실제 Git과의 차이, 선택 기능의 한계를 설명
- [ ] 환경·날짜·Git 커밋·시험 출력 기록, 최종 인수

사용자 직접 설명·실제 최종 제출·최소 버전·공식 평가: NOT_VERIFIED. 이 장은 교안 작성의 종료이며 추가 장을 작성하지 않는다.
