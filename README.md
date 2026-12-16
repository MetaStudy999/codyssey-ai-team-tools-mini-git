# 미션 B5-2 · Mini Git

파일이 언제 어떻게 바뀌었는지 기록하는 작은 프로그램 만들기 — 커밋 그래프, 탐색, 역색인과 정렬 알고리즘으로 버전 관리 원리를 학습한다.

> 필수 Mini Git CLI 구현 완료. PR #3 병합 후 Python 3.10·3.12 원격 자동 시험 각각 31/31 PASS, 실행 줄 99.3%. [최종 평가 준비 및 최신 증거](docs/evidence/final-preparation.md)에는 FP01~FP10 범위, 후속 36개 후보 시험, 시연 및 분기 그래프 성능을 기록한다. 원격 후보 시험 결과는 해당 PR에서 확인한다.

**대상별 바로가기:** [AI 평가·전문가](docs/evaluation/EVALUATION_GUIDE.md) · [입문자](#13-장별-따라하기) · [개발자](#12-빠른-시작) · [발표·포트폴리오](#19-발표-및-포트폴리오) · [AI 운영 지침](AGENTS.md)

## 01. 프로젝트 소개
파일이 언제 어떻게 바뀌었는지 기록하는 작은 프로그램 만들기 — 커밋 그래프, 탐색, 역색인과 정렬 알고리즘으로 버전 관리 원리를 학습한다.

## 02. 프로젝트 기본 정보
| 항목 | 내용 |
|---|---|
| 미션 | B5-2 |
| 분야 | AI/SW 기초 · 자료구조와 알고리즘 |
| 학습시간 | 80시간 (공식 기준, 실제 투입 시간 아님) |
| 학습 목차 | 13장 (신규) |
| 필수/선택 | 필수 |
| 저장소 | https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git |

[공식 미션](docs/mission.md) · [공통 양식](README_TEMPLATE.md) · [맞춤형 운영 전략](docs/mission-profile.md)

## 03. 문제 정의
변경 이력과 브랜치 관계를 효율적으로 기록·탐색하는 구조가 필요하다. 실제 Git 전체가 아닌 커밋 메타데이터 중심의 시뮬레이터를 구현한다.

## 04. 학습 목표
방향성 비순환 그래프(DAG), 부모 우선 로그, 너비 우선 탐색(BFS), 조상 탐색, 역색인 및 직접 정렬의 평균/최악 복잡도와 안정성을 설명한다.

**DAG가 필요한 이유와 이력 불변성(공식 E12 / 재평가 #12):** 방향성 비순환 그래프(Directed Acyclic Graph, DAG)는 커밋이 이미 만들어진 부모만 참조하도록 하므로 분기·다중 부모 관계를 표현하면서 과거와 미래의 선후를 보존한다. A가 B의 부모이고 B가 A의 부모라면 둘 다 상대보다 먼저 나와야 하므로 부모 우선 LOG의 위상 정렬이 성립하지 않는다. 조상 탐색도 선후 의미가 깨지고, 방문 기록이 없으면 무한 순회할 수 있다(현재 ANCESTORS는 방문 집합으로 반복을 막는다). [Commit과 Repository](src/mini_git/repository.py)는 `@dataclass(frozen=True)`, 부모 ID 튜플(tuple), 읽기 전용 커밋 사전 및 `add_commit()`의 기존 부모 존재·중복 검사로 생성된 기록을 일반 저장소 API에서 변경하지 않고 추가한다. 생성 순번이 반드시 앞선 부모에게만 감소하므로 사이클을 만들 수 없다. 브랜치와 HEAD는 위치만 이동한다. [parent_first()](src/mini_git/graph.py)는 출력 개수와 전체 개수가 다르면 `cycle detected`로 방어한다. INIT은 메모리 이력을 명시적으로 초기화하므로 영구 보존·암호학적 변조 방지를 의미하지 않는다. [실제 근거와 검증](docs/evaluation/evidence.md#b5-2-e12).

## 05. 구현 현황
필수 명령과 오류 처리를 실행할 수 있다. 13장 교안 및 실습과 공식 평가 20문항을 유지한다. [제1장 기존 교안](docs/chapters/01-mission-intro.md)

[10단계 진행 현황](docs/progress.md)

## 06. 핵심 기능
`INIT`, `BRANCH`, `SWITCH`, `COMMIT`, 기본 `LOG`, `PATH`, `ANCESTORS`, 키워드·작성자 `SEARCH`, 날짜·작성자 옵션 `LOG`, `exit`/`quit`을 지원한다. CLI에는 Diff·Merge 명령이나 두 정렬 알고리즘 비교 기능이 포함되지 않는다. 해당 항목은 필수가 아닌 [제12장 선택 실습](docs/labs/12-optional-diff-merge-and-sorting.md)에서 다룬다.

## 07. 기술 스택
Python 3.10 이상, list/dict/set 등 기본 자료형 사용 가능. 그래프 전용 라이브러리 및 sorted()/list.sort() 등 표준 정렬 API 금지.

## 08. 시스템 아키텍처
CLI/REPL → `MiniGit.execute` → 저장소(커밋·브랜치·HEAD·사용자·역색인) → 명령별 그래프 탐색·검색·정렬.

## 09. 내부 동작 원리
INIT으로 main/사용자 설정 → 브랜치와 HEAD 관리 → COMMIT 생성 및 역색인 갱신 → LOG 부모 우선 출력 → PATH는 부모 간선을 무방향으로 탐색하고 동률은 경로 문자열 사전순 선택.

**카운터와 난수 기반 해시 식별자의 차이(공식 E20 / 재평가 #18):** 현재 `Repository._next_hash()`는 순차 카운터로 c000001, c000002를 만들고 기존 ID와 충돌하면 다시 시도한다. 동일한 새 세션·커밋 생성 순서에서 같은 ID가 재현되므로 고정 기대값 시험과 디버깅이 쉽다. 같은 세션에서 INIT해도 카운터가 유지된다. 난수 기반은 같은 입력이라도 보통 ID가 달라 정적 기대값 시험이 실패할 수 있으며, 세션 전체 발급 ID를 확인·재시도하고 한도를 두어 실패를 처리해야 한다. 시험에서는 고정 난수 시드 또는 결정적 ID 생성기를 주입하거나 실제 반환 ID로 부모·PATH·검색 관계를 검사한다. 의도적인 A, A, B 후보로 충돌 시험을 하고 커밋 시각도 고정하면 전체 메타데이터 재현이 가능하다. 디버깅 시 발급 ID, 입력 및 부모 관계를 기록한다. 난수 방식은 설계안이고 현재는 암호학적 콘텐츠 해시가 아닌 카운터 ID를 사용한다. [현재 코드](src/mini_git/repository.py) · [시험과 설명](docs/evaluation/evidence.md#b5-2-e20).

## 10. 프로젝트 구조
- 실행 시작점 [main.py](main.py) · 실제 명령 파서 [cli.py](src/mini_git/cli.py)
- 커밋·브랜치·HEAD 상태 [repository.py](src/mini_git/repository.py)
- 그래프 탐색 [graph.py](src/mini_git/graph.py), 역색인 [search_index.py](src/mini_git/search_index.py), 안정 병합 정렬 [sorting.py](src/mini_git/sorting.py)
- 자동 시험 [시험 분류와 실행 방법](tests/README.md), [미션](docs/mission.md), [평가](docs/evaluation/criteria.md), [원본 보관](backup/)

[입문자 핵심 코드와 그래프 읽기](docs/design/beginner-code-guide.md) · [통합 설계 표준](docs/design/README.md) · [요구사항·교안·시험·평가·발표 연결표](docs/design/knowledge-map.md) · [구조 개선 검증](docs/evidence/kp-verification.md)

루트 소스 파일은 기존 실행 및 import를 유지하는 호환 진입점이며 실제 구현은 `src/mini_git/`에 있다. 기존 `backup/`은 보존한다.

## 11. 개발환경
Python 3.10 이상. 기본 자료형·문자열·파일 입출력·시간 처리 허용. 메모리상 동작으로 충분하며 네트워크 및 파일 추적은 범위 밖.

## 12. 빠른 시작
저장소 열기(기존 작업 폴더와 충돌하지 않는 위치에서 실행):

```bash
git clone https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git.git
cd codyssey-ai-team-tools-mini-git
```

저장소 루트에서 실행한다. `python` 명령이 Python 3을 가리키는 환경에서는 `python main.py`도 사용할 수 있다.

```bash
python3 --version
python3 main.py
```

`mini-git>` 프롬프트에서 다음 명령을 한 줄씩 입력한다.

```text
INIT "Alice Kim"
COMMIT "Initial commit"
BRANCH feature
SWITCH feature
COMMIT "Add login feature"
SWITCH main
COMMIT "Add payment feature"
LOG
PATH c000002 c000003
ANCESTORS c000002
SEARCH "login feature"
SEARCH --author="Alice Kim"
LOG --sort-by=date
LOG --sort-by=author
QUIT
```

명령 이름의 대소문자는 자유다. 공백이 들어간 인자는 따옴표로 묶는다. 기본 `LOG`는 모든 브랜치의 커밋을 부모 우선으로 보여준다. 옵션 `LOG`는 날짜 또는 작성자 오름차순으로 출력한다. 키워드 검색은 대소문자를 무시하며, 여러 단어를 입력하면 연속된 토큰을 찾는다. 작성자 검색은 이름이 정확히 일치하는 커밋을 반환한다. `INIT`을 다시 실행하면 현재 이력과 인덱스가 비워지고 같은 프로세스의 ID 카운터는 이어진다.

## 13. 장별 따라하기

공식 미션과 평가항목에 연결한 13장 학습 목차다. [원본 백업](backup/)과 [이전 제1장 교안](docs/chapters/01-mission-intro.md)도 열람할 수 있다.

### 제1장. 미션 이해와 버전 관리 원리

[제1장 따라하기 교안](docs/chapters/01-mission-and-version-control.md) · [제1장 실습](docs/labs/01-mission-and-version-control.md) — 문서 작성 완료, 실제 실습 미검증.

- 1.1 Git과 Mini Git의 차이 및 필수 제출물
- 1.2 커밋·브랜치·HEAD·해시·메타데이터 개념
- 1.3 방향성 비순환 그래프(DAG)와 학습 목표

### 제2장. 개발환경과 시스템 설계

[제2장 따라하기 교안](docs/chapters/02-environment-and-system-design.md) · [제2장 실습](docs/labs/02-environment-and-system-design.md) — 문서 작성 완료, 실제 실습 미검증.

- 2.1 Python 3.10 이상 및 실행 환경 확인
- 2.2 저장소·명령 파서·탐색/정렬/색인 모듈 설계
- 2.3 기본 자료형 허용 및 그래프/정렬 라이브러리 제한
- 2.4 테스트·주석·docstring 및 문서화 기준

### 제3장. 커밋 노드와 저장소 자료구조

[제3장 따라하기 교안](docs/chapters/03-commit-node-and-repository.md) · [제3장 실습](docs/labs/03-commit-node-and-repository.md) — 독립 예제 9/9 PASS, 사용자 환경·통합 미검증.

- 3.1 hash/message/author/timestamp/parents 설계
- 3.2 세션 내 고유 해시 생성 및 충돌 방지
- 3.3 키-값 조회·브랜치·현재 사용자 상태 분리
- 3.4 부모 관계와 DAG 불변 조건 검증

### 제4장. 초기화·브랜치·커밋 명령 구현

[제4장 따라하기 교안](docs/chapters/04-init-branch-commit.md) · [제4장 실습](docs/labs/04-init-branch-commit.md) — 독립 시험 9/9 PASS, 통합·사용자 환경 미검증.

- 4.1 INIT 및 main/HEAD/현재 사용자 초기화
- 4.2 BRANCH와 SWITCH의 포인터 이동
- 4.3 COMMIT 생성 및 부모·브랜치·역색인 갱신
- 4.4 초기 커밋·분기·잘못된 브랜치 처리

### 제5장. 그래프 구조와 부모 우선 로그

[제5장 따라하기 교안](docs/chapters/05-graph-and-parent-first-log.md) · [제5장 실습](docs/labs/05-graph-and-parent-first-log.md) — 독립 시험 9/9 PASS, 통합·사용자 환경 미검증.

- 5.1 그래프 방향 및 부모·자식 관계
- 5.2 위상 정렬 성격의 부모 우선 출력
- 5.3 LOG의 hash/author/timestamp/message 표시
- 5.4 분기·다중 부모 구조 및 사이클 방지 시험

### 제6장. 최단 경로 탐색

[제6장 따라하기 교안](docs/chapters/06-shortest-path-search.md) · [제6장 실습](docs/labs/06-shortest-path-search.md) — 독립 시험 10/10 PASS, 전체 통합 미검증.

- 6.1 무방향 간선과 너비 우선 탐색(BFS)
- 6.2 PATH 및 간선 수 최소 경로
- 6.3 복수 최단 경로의 경로 문자열 사전순 선택
- 6.4 동일 노드·연결 단절·No path·탐색 복잡도

### 제7장. 조상 커밋 탐색

[제7장 따라하기 교안](docs/chapters/07-ancestor-search.md) · [제7장 실습](docs/labs/07-ancestor-search.md) — 독립 시험 10/10 PASS, 전체 통합 미검증.

- 7.1 부모 방향 탐색과 도달 가능한 조상
- 7.2 깊이 우선 또는 너비 우선 탐색 및 방문 관리
- 7.3 ANCESTORS 중복·누락 방지
- 7.4 무방향 PATH와 부모 방향 탐색의 차이

### 제8장. 역색인 기반 검색

[제8장 따라하기 교안](docs/chapters/08-inverted-index-search.md) · [제8장 실습](docs/labs/08-inverted-index-search.md) — 독립 시험 10/10 PASS, 전체 통합 미검증.

- 8.1 키워드 split/lower 정규화와 작성자 인덱스
- 8.2 커밋 시 keyword/author 역색인 갱신
- 8.3 SEARCH 및 SEARCH --author 구현
- 8.4 후보 조회와 전체 순회 비교 및 시간복잡도

### 제9장. 정렬 알고리즘 직접 구현

[제9장 따라하기 교안](docs/chapters/09-manual-sorting.md) · [제9장 실습](docs/labs/09-manual-sorting.md) — 독립 정렬 시험 10/10 PASS, 전체 통합 미검증.

- 9.1 정렬·비교 기준·안정성 개념
- 9.2 sorted()/list.sort() 없이 알고리즘 구현
- 9.3 LOG --sort-by=date/author 및 동률 규칙
- 9.4 평균/최악 복잡도와 부모 선후 유지 확장 조건

### 제10장. CLI·REPL 및 오류 표준

[제10장 따라하기 교안](docs/chapters/10-cli-repl-and-errors.md) · [제10장 실습](docs/labs/10-cli-repl-and-errors.md) — CLI 통합 시험 8/8 PASS, 최종 인수 미검증.

- 10.1 mini-git> 반복 입력·파싱·exit/quit
- 10.2 명령어 대소문자·공백·따옴표 처리
- 10.3 --author 및 --sort-by 옵션 처리
- 10.4 Invalid args·Unknown branch·Unknown commit 검증

### 제11장. 통합 실습 및 검증

[제11장 따라하기 교안](docs/chapters/11-integration-and-verification.md) · [제11장 실습](docs/labs/11-integration-and-verification.md) — 통합 시험 8/8 PASS, 10배 입력 실측, 최종 인수 미검증.

- 11.1 INIT부터 분기 커밋·LOG·탐색·검색·정렬 시나리오
- 11.2 최단 경로 동률·중복 해시·오류·경계 사례
- 11.3 소스의 금지 API·모듈·주석 검토
- 11.4 커밋 10배 증가 시 병목·재현성·개선 분석

### 제12장. 선택 과제: 비교·병합·정렬 성능

[제12장 따라하기 교안](docs/chapters/12-optional-diff-merge-and-sorting.md) · [제12장 실습](docs/labs/12-optional-diff-merge-and-sorting.md) — 선택 6/6 및 기존 통합 8/8 PASS, 실제 인수 미검증.

- 12.1 Diff 줄 단위 추가·삭제·공통 출력
- 12.2 Merge와 두 부모 커밋 생성
- 12.3 정렬 알고리즘 2종 이상 구현 및 입력 크기별 시간 비교
- 12.4 선택 구현과 필수 요구사항 분리

### 제13장. 제출물 및 기술 설명 정리

[제13장 따라하기 교안](docs/chapters/13-deliverables-and-technical-explanation.md) · [제13장 실습](docs/labs/13-deliverables-and-technical-explanation.md) — 신규 3/3 및 기존 14/14 PASS, 전체 교안 13/13장 완료, 실제 인수 미검증.

- 13.1 엔트리 포인트와 README 실행 방법
- 13.2 필수 명령·자료구조·검증 결과 정리
- 13.3 알고리즘 선택·복잡도·대안·한계 설명
- 13.4 실제 Git과 Mini Git의 범위 및 포트폴리오 활용

## 14. 실행 화면 및 시연
위 예제의 `PATH c000002 c000003`은 `Path: c000002->c000001->c000003`을 출력한다. [CLI 시연 절차와 실제 로그](docs/presentation/demo.md)

## 15. 기능 시험 및 검증
[최종 평가 준비 확인](docs/evidence/final-preparation.md) · [후속 품질 검증](docs/evidence/quality-followup.md) · [구조 개선 최종 원격 검증](docs/evidence/kp-verification.md#kp01kp10-최종-원격-검증-및-병합-기록) · [시험 지도](tests/README.md)

```bash
python3 -B -m unittest -v
```

이전 Python 3.10.22·3.12.3 실행 검증 및 KP01~KP10 원격 양쪽 버전 검증을 보존한다. 후속 시험은 제품 실행 줄 커버리지도 측정한다. 사용자 직접 재현은 `NOT_VERIFIED`다. [요구사항·시험 추적표](docs/evaluation/traceability.md)

## 16. 평가 준비
[공식 평가 원문](docs/evaluation/criteria.md) · [요구사항 및 평가 추적표](docs/evaluation/traceability.md) · [미션 요구사항](docs/mission.md)

공식 체크리스트 20문항에 로컬 시험 또는 코드 설명 근거를 연결했다. 학습자 직접 설명·재현 여부는 `NOT_VERIFIED`다. 재평가에서 지적된 DAG·이력 불변성은 [공식 E12](docs/evaluation/evidence.md#b5-2-e12), 10배 입력·인덱스 분산은 [공식 E17](docs/evaluation/evidence.md#b5-2-e17), 카운터와 난수의 시험 영향은 [공식 E20](docs/evaluation/evidence.md#b5-2-e20)에 연결한다. 재평가 화면 #18은 이 마지막 질문을 의미하며 공식 E18(PATH 방향 변경)은 그대로 유지한다.

[20문항 핵심 답변](docs/evaluation/quick-review.md) · [독립 검증 절차](docs/evaluation/independent-verification.md) · [실전 평가 안내](docs/evaluation/EVALUATION_GUIDE.md) · [답변](docs/evaluation/answers.md) · [근거 목록](docs/evaluation/evidence.md) · [재현 절차](docs/evaluation/reproduction.md) · [학습자 체크리스트](docs/evaluation/checklist.md) · [모의 평가](docs/evaluation/rehearsal.md)

## 17. 트러블슈팅
HEAD와 활성 브랜치 불일치, 중복 해시, 사이클, 탐색 방향 혼동, 최단 경로 동률, 역색인 갱신 누락, 정렬 API 금지 위반을 우선 확인한다.

## 18. 한계 및 확장 방향
실제 Git의 파일 객체·네트워크·영속성을 구현하지 않는다. 기본 LOG와 옵션 정렬 규칙을 구분하고 부모 선후를 동시에 유지하는 강화 조건은 확장 질문으로 설명한다.

### 대규모 커밋 증가 병목 및 자료구조 개선(공식 E17 / 재평가 #17)

V는 커밋 수, E는 연결 수, k는 일치하는 결과 수다. 현재 [graph.py](src/mini_git/graph.py)의 LOG/PATH는 호출할 때마다 자식 색인(child_index)을 재구성하여 O(V+E), 옵션 LOG는 직접 병합 정렬(merge sort)로 O(V log V), 역색인은 단일 단어 기준 평균 O(1+k)이다. 커밋 수와 연결 수가 10배이고 희소 검색 결과가 고정이라면 그래프 전체 처리량은 약 10배, 전체 정렬은 10배보다 더 증가하는 경향이 있으며, 자주 나오는 키워드는 k도 커져 후보 처리·결과 출력·메모리가 병목이 된다.

**실제 성능 측정(2026-12-16, ChatGPT 클라우드 Python 3.12.16, 1회 예열 이후 7회 중앙값, 터미널 출력 제외):** 현재 기존 구현을 사용하여 `python3 -B scripts/benchmark.py --sizes 10000 100000 --repeats 7`로 커밋 1만→10만 건을 측정했다. 키워드·작성자 검색의 결과를 전체 순회와 비교하여 모두 일치함을 확인했다.

| 항목 | 10,000건 | 100,000건 |
|---|---:|---:|
| 기본 LOG(ms) | 4.569729 | 261.484691 |
| PATH(ms) | 17.577407 | 552.855150 |
| 작성자 정렬(ms) | 23.859082 | 359.917142 |
| common 역색인 검색(ms, 모든 커밋 일치) | 0.866865 | 22.747769 |
| unique 역색인 검색(ms, 1건 일치) | 0.000892 | 0.000791 |
| 생성 후 추적 메모리(KiB) | 7,824.7 | 85,082.7 |

이는 이 환경과 선형 그래프에서의 관측값이다. 추적 메모리는 tracemalloc의 파이썬 할당값(프로세스 RSS 아님)이며 시간은 CPU·캐시·할당 등 측정 조건에 따라 달라진다. 관측치만으로 개별 원인을 확정하거나 성능 개선을 보장하지 않는다.

**구체적 개선 설계 — 미구현 제안:**

- 그래프: 커밋 추가 시 부모별 자식 목록을 증분 갱신해 매 요청의 전체 색인 구축을 피한다. 캐시에는 저장소 세대/버전을 붙이고 INIT 및 커밋 추가 시 무효화한다. 탐색·전체 출력의 최악 O(V+E)는 그대로 남는다.
- 역색인 자료구조: 키워드/작성자별 커밋 ID 나열 목록(포스팅 리스트, Posting List)을 정수형 등록 순번이나 압축 배열로 보관하고, 구문 검색에 필요한 전체 토큰은 커밋별 한 곳에서 관리한다. 현재 메시지 토큰 튜플은 같은 커밋에서 여러 키워드가 동일 객체를 참조하지만 각 키워드 사전의 항목 수는 여전히 증가한다. 가장 작은 후보부터 교집합을 처리하고 연속 토큰을 검증한다.
- **인덱스 분산(샤딩, Sharding):** 정규화된 keyword와 정확한 author를 구분하는 접두사+안정적인 해시로 S개 색인 파티션 중 하나에 배치한다. 예를 들어 S=4라면 `stable_hash("keyword:login") % 4`로 담당 파티션을 고른다. 조회는 동일 규칙으로 직접 라우팅하며 모든 커밋을 훑지 않는다. 이는 ID 생성 방식과 별개의 라우팅 해시다. 균등 분포일 때 파티션당 저장 부담은 평균적으로 약 1/S이지만 전체 저장량 또는 총 작업량이 1/S가 되는 것은 아니다.
- 핫 키(Hot Key)인 common처럼 매우 빈번한 한 단어는 키 기준 분산만으로 한 파티션에 쏠린다. 등록 순번/커밋 ID 범위를 기준으로 그 단어의 포스팅을 여러 조각으로 나누고, 관련 조각만 병렬 조회 후 등록 순서대로 병합·중복 제거한다. 여러 토큰의 검색은 전역 후보 크기를 비교하고 교집합, 구문 순서 검사까지 수행해야 한다. 분산 후에도 k개 결과를 모두 반환하면 O(k)는 피할 수 없다.
- 정렬: 정렬용 색인/캐시 또는 페이지 조회가 허용될 때 범위 조회를 검토한다. 미션의 직접 정렬 요구와 현재 모든 결과 출력 의미는 유지한다. 인덱스 분산은 향후 대규모 확장안이며 현재 제품은 단일 프로세스 메모리 구조다.

[상세 기준 및 원본 측정 출력](docs/evaluation/evidence.md#b5-2-e17) · [측정 스크립트](scripts/benchmark.py)

## 19. 발표 및 포트폴리오
발표·질의응답 10분을 제안한다. 실제 커밋 그래프와 최단 경로, 역색인, 직접 정렬의 코드와 관측 결과를 사용한다.

[슬라이드 원고](docs/presentation/slides.md) · [발표 대본](docs/presentation/script.md) · [CLI 시연](docs/presentation/demo.md) · [포트폴리오 요약](docs/presentation/portfolio.md) · [최종 리허설 체크리스트](docs/presentation/final-rehearsal.md). 학습자 직접 리허설·발표는 `NOT_VERIFIED`다.

## 20. 개발 이력 및 참고 자료
기존 18장 및 제1장 상세 교안과 공식 원문 보존. 실제 구현·시험·학습자 직접 기여는 별도 검증.

[Git 이력](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/commits/main/) · [원본 백업](backup/) · [이전 목차 원본(참고)](backup/README.md) · [공통 운영 지침](AGENTS.md). 기술 선택 기록·라이선스·사용자 직접 수행 기록은 확인 후 반영한다.
