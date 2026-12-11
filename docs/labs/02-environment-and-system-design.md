# B5-2 제2장 실습. 개발환경과 시스템 설계

> 문서 작성 완료 · 사용자 환경 실제 실행 NOT_VERIFIED. 예제와 실제 미션 검증을 구분한다.

[교안](../chapters/02-environment-and-system-design.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md) · [추적표](../evaluation/traceability.md)

**목표:** Python 3.10 이상 및 격리 가상환경을 확인한다. 커밋 저장소·명령 파서·탐색·색인·정렬의 책임을 구분한다. 허용 자료형과 금지 라이브러리를 설명하고 독립 시험을 계획한다.

**준비:** Bash, Git, Python 3.10 이상. 예상 30~60분. 임시 작업 환경만 사용한다.

## 실습 2.1 — 버전 확인과 별도 가상환경

실행 위치: 미션 저장소 최상위.

```bash
git rev-parse HEAD
python3 --version
python3 -c 'import sys; print(sys.executable); assert sys.version_info >= (3, 10), "Python 3.10+ required"'
work=$(mktemp -d)
printf 'Practice workspace: %s\n' "$work"
python3 -m venv "$work/.venv"
"$work/.venv/bin/python" --version
```

-m venv는 파이썬 환경을 분리한다. 임시 디렉터리이므로 기존 저장소의 소스와 설정은 변경하지 않는다. 실패 시 Python 버전/venv 지원을 확인한다. 실습 종료 후 자신이 만든 임시 폴더만 확인하고 정리한다.

## 실습 2.2 — 자료구조 책임 확인

아래는 학습용 가상 자료이며 실제 커밋 저장소나 Mini Git 구현이 아니다.

```bash
python3 - <<'PY'
commits = {
    'A': {'message': 'initial', 'parents': []},
    'B': {'message': 'feature', 'parents': ['A']},
}
branches = {'main': 'A', 'feature': 'B'}
head = 'feature'
user = 'Alice'
print('branch:', head)
print('commit:', branches[head])
print('parents:', commits[branches[head]]['parents'])
print('author:', user)
PY
```

dict는 키-값 참조, list는 부모 목록이다. 예상: branch: feature, commit: B, parents: ['A'], author: Alice. 실제 Git의 브랜치를 만들지 않는다. 원문의 저장소/브랜치/HEAD/사용자 분리 개념을 설명한다.

## 실습 2.3 — 문서 문자열과 독립 시험

```bash
python3 - <<'PY'
import unittest

def message_tokens(message):
    """Return unique lower-case words split on whitespace."""
    return set(message.lower().split())

class TokenTests(unittest.TestCase):
    def test_case_and_duplicates(self):
        self.assertEqual(message_tokens('Login login API'), {'login', 'api'})
    def test_empty(self):
        self.assertEqual(message_tokens(''), set())
    def test_whitespace(self):
        self.assertEqual(message_tokens('A   B'), {'a', 'b'})

unittest.main(argv=['practice'])
PY
```

lower는 소문자 변환, split은 공백 기준 분리, set은 중복 제거다. 이 미션에서는 set 사용이 허용된다. 예상은 시험 3개 OK다. 역색인 전체 기능을 구현한 것은 아니다. 실제 검색에서는 토큰별 커밋 목록 갱신 및 검색 결과를 시험한다.

## 실습 2.4 — 테스트 명세 작성

| 계획 시험 | 기대 |
|---|---|
| 최초 커밋 | 부모 없음 |
| 브랜치 전환 | 활성 브랜치만 변경 |
| LOG | 모든 부모가 자식보다 먼저 |
| PATH | 최소 간선 수, 동률 사전순, 없으면 No path |
| ANCESTORS | 조상 누락/중복 없음 |
| 직접 정렬 | 날짜/작성자 기준 및 금지 API 미사용 |
| 검색 | 인덱스 갱신 및 토큰 정규화 |

실제 구현 시 독립 함수와 단위 테스트를 연결한다. 정렬 결과를 만들기 위해 sorted/list.sort를 사용하는 코드는 작성하지 않는다. 원문 실행 예인 python main.py는 실행 파일이 완성된 후 검증한다.

오류 대응: Python 3.10 미만은 환경 준비가 차단된 상태다. 테스트 실패 시 예상 토큰·부모·해시를 비교한다. 실제 커밋 기록을 수정하지 않고 가상 입력으로 검증한다.

## 실습 완료 체크리스트

- [ ] Python 버전·가상환경 확인
- [ ] 자료구조/모듈의 역할 및 제한을 설명
- [ ] 교육 예제 실행 및 기대값과 실제값 비교
- [ ] 관련 평가 질문 및 실제 시험 계획 확인

## 실제 수행 기록

| 항목 | 기록 |
|---|---|
| 날짜·환경·커밋 | 미기록 |
| 명령·실제 출력 | 미실행 |
| 오류·조치 | 미확인 |
| 사용자 직접 재현 | NOT_VERIFIED |

교육 예제 성공은 실제 Mini 프로그램의 기능 PASS가 아니다.
