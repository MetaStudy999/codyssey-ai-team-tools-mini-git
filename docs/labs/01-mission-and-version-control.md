# B5-2 제1장 실습. 미션 이해와 버전 관리 원리

> 상태: 실습 문서 작성 완료 · 실제 실행 NOT_VERIFIED. 예시·예상 출력과 관측 결과를 구분한다.

[제1장 교안](../chapters/01-mission-and-version-control.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md) · [추적표](../evaluation/traceability.md)

**실습 목표:** Git과 Mini Git의 기능 범위 및 필수 제출물을 구분한다. 커밋·브랜치·HEAD·해시·메타데이터의 관계를 설명한다. 커밋 그래프에서 부모 관계·부모 우선 로그·최단 경로·조상을 구분한다.

**준비:** Linux Bash, Git, Python 3.10 이상(버전 확인; 설치는 후속 장). 예상 소요 20~35분(학습자에 따라 다름). 운영 서비스 변경이나 패키지 설치는 하지 않는다.

## 실습 1.1 — 실제 Git 저장소 관찰

**실행 위치:** 이 미션 저장소 최상위의 Linux Bash. 읽기 전용이며 커밋을 생성하거나 브랜치를 변경하지 않는다.

```bash
pwd
git rev-parse --show-toplevel
git rev-parse --short HEAD
git branch --show-current
git log -3 --format='%h parents=%p'
python3 --version
```

- git rev-parse는 저장소 경로와 현재 커밋의 짧은 식별자를 보여 준다.
- git branch --show-current는 현재 브랜치 이름을 출력한다. 분리된 HEAD이면 빈 출력일 수 있다.
- git log -3은 최근 세 커밋을 조회한다. %h는 커밋 축약 해시, %p는 부모의 축약 해시다.
- 실제 값은 환경마다 다르다. 이는 기존 Git 관찰이며 Mini Git 구현 증거가 아니다. Python 3.10 이상 여부를 확인한다.

## 실습 1.2 — 가상 커밋 그래프 관찰

다음은 가상 노드 정보만 표시하는 교육용 Python 예제다. 그래프 탐색 알고리즘을 구현한 것이 아니며 실제 저장소는 변경하지 않는다.

```bash
python3 - <<'PY'
commits = [
    ('A', 'Initial commit', []),
    ('B', 'Add login feature', ['A']),
    ('C', 'Add payment feature', ['A']),
]
for commit_id, message, parents in commits:
    print(commit_id, message, 'parents:', parents)
print('main -> C')
print('feature -> B')
PY
```

- commits는 세 노드의 학습용 배열이다. for는 노드별 정보를 출력한다.
- 예상: A의 부모는 빈 목록, B와 C의 부모는 A, main은 C, feature는 B.
- 위 출력은 실제 Git 커밋이나 최종 Mini Git 명령 결과가 아니다.

## 실습 1.3 — 그래프 탐색 결과를 손으로 예측

| 가상 입력 | 기대 결과 |
|---|---|
| LOG | A 먼저, B/C는 그 이후 |
| PATH B C | B → A → C |
| ANCESTORS B | A |
| PATH A A | A (길이 0의 경로; 동일 노드 시험 계획) |

동률 그래프에서 A→B→D와 A→C→D가 모두 두 간선이면 사전순이 앞서는 A→B→D를 선택하는 원리를 설명한다. 이 가상 식별자는 실제 프로그램이 실행 후 생성하는 hash와 다르다.

### 오류 대응

- Git 저장소가 아니라는 오류: 경로를 확인하고 올바른 미션 폴더로 이동한다.
- Git의 기본 log 순서를 Mini Git LOG의 부모 우선 요구사항과 혼동하지 않는다.
- Python 버전이 부족하면 기록하고 제2장에서 준비한다. 실제 Mini Git 실행 파일을 찾지 못했으면 미구현/미확인으로 기록한다.

## 실습 완료 체크리스트

- [ ] 공식 미션과 필수 결과물을 읽고 설명했다.
- [ ] 예제 실행 또는 관측을 직접 수행했다.
- [ ] 예상 결과와 실제 결과를 구분하여 기록했다.
- [ ] 관련 평가 질의에 답변하고 부족한 개념을 표시했다.

## 실제 수행 기록 (사용자 작성)

| 항목 | 값 |
|---|---|
| 날짜·시간 / 환경 / Git 커밋 | 미기록 |
| 실제 명령과 출력 | 미실행 |
| 예상과 일치 여부 | NOT_VERIFIED |
| 개인 이해도·재현 여부 | 미확인 |

가상 예제는 SIMULATED 또는 REFERENCE로 표시하고, 실제 미션 증거는 후속 장에서 확보한다.
