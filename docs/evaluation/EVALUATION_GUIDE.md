# B5-2 실전 평가 현장 안내

평가 추적 ID로 검색하여 핵심 답변 → 기술 설명 → 근거 → 재현 → 심화 순으로 확인한다. 실제 근거 없는 항목은 미검증이라고 답한다.

[공식 평가](criteria.md) · [추적표](traceability.md) · [실제 로컬 결과](../progress.md#단계-07-후속-실제-시험). 학습자 직접 재현과 공식 채점은 `NOT_VERIFIED`다.

[20문항 핵심 답변](quick-review.md) · [최신 시험/시연 증거](../evidence/final-preparation.md) · [독립 검증 지시문](independent-verification.md)

## 사전 점검

Python 3.10 이상, 실행 진입점·현재 커밋 확인 후 새 메모리 세션과 가상 데이터 사용. sorted()/list.sort() 등 표준 정렬 API 및 그래프 전용 라이브러리 금지. 저장소 루트에서 `python3 main.py`로 실행한다.
코드/증거 검색 10초, 재현 시작 30초는 자체 훈련 목표이다. 실제 hash를 사용하고 테스트 그래프를 미리 준비한다. 실패 시 입력·로그 보존, 새 세션으로 복구. 실제 확보한 대체 캡처만 사용한다.

[문항별 학습자 재현·설명 체크리스트](checklist.md) · [모의 평가 질문](rehearsal.md) · [CLI 시연 절차와 실제 로그](../presentation/demo.md)

## B5-2-E01

**공식 질의:** `INIT <user_name>` 실행 후 `main` 브랜치/HEAD/현재 사용자 설정이 정상적으로 초기화되어 있는가?

**핵심 답변**

INIT은 main 브랜치와 HEAD, 현재 작성자를 초기화한다. 첫 커밋 전 main의 끝은 None이다.

**학습:** 3·4·10장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R05 / B5-2-T05

[answers](answers.md#b5-2-e01) · [explanations](explanations.md#b5-2-e01) · [evidence](evidence.md#b5-2-e01) · [reproduction](reproduction.md#b5-2-e01) · [expert-qa](expert-qa.md#b5-2-e01)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E02

**공식 질의:** `BRANCH <name>` 생성 후 `SWITCH <name>`로 전환되며, 이후 `COMMIT`이 해당 브랜치에 반영되는가?

**핵심 답변**

BRANCH는 현재 커밋 참조를 복사하고 SWITCH는 HEAD를 바꾼다. COMMIT은 활성 브랜치의 끝을 옮긴다.

**학습:** 3·4장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R05 / B5-2-T05

[answers](answers.md#b5-2-e02) · [explanations](explanations.md#b5-2-e02) · [evidence](evidence.md#b5-2-e02) · [reproduction](reproduction.md#b5-2-e02) · [expert-qa](expert-qa.md#b5-2-e02)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E03

**공식 질의:** `LOG`가 “부모 커밋이 자식 커밋보다 먼저” 출력되도록 동작하는가?

**핵심 답변**

기본 LOG는 모든 부모가 출력된 다음 자식을 출력한다.

**학습:** 5·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R06 / B5-2-T06

[answers](answers.md#b5-2-e03) · [explanations](explanations.md#b5-2-e03) · [evidence](evidence.md#b5-2-e03) · [reproduction](reproduction.md#b5-2-e03) · [expert-qa](expert-qa.md#b5-2-e03)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E04

**공식 질의:** `PATH <a> <b>`가 경로가 있으면 최단 경로를, 없으면 `No path`를 출력하는가?

**핵심 답변**

무방향 너비 우선 탐색(BFS)으로 최소 간선 경로를 찾고 동률은 경로 문자열의 사전순으로 결정한다. 단절 시 `No path`를 출력한다.

**학습:** 6·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R08 / B5-2-T08

[answers](answers.md#b5-2-e04) · [explanations](explanations.md#b5-2-e04) · [evidence](evidence.md#b5-2-e04) · [reproduction](reproduction.md#b5-2-e04) · [expert-qa](expert-qa.md#b5-2-e04)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E05

**공식 질의:** `ANCESTORS <hash>`가 모든 조상을 빠짐없이 출력하는가?

**핵심 답변**

ANCESTORS는 부모 링크로 도달하는 노드를 한 번씩 반환한다.

**학습:** 7·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R09 / B5-2-T09

[answers](answers.md#b5-2-e05) · [explanations](explanations.md#b5-2-e05) · [evidence](evidence.md#b5-2-e05) · [reproduction](reproduction.md#b5-2-e05) · [expert-qa](expert-qa.md#b5-2-e05)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E06

**공식 질의:** `SEARCH <keyword>` / `SEARCH --author=<name>` / `LOG --sort-by=date|author`가 요구사항대로 동작하는가?

**핵심 답변**

SEARCH는 역색인을 조회하고 LOG 옵션은 날짜 또는 작성자 기준으로 직접 병합 정렬한다.

**학습:** 8·9·10·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R03 / B5-2-T03; B5-2-R07 / B5-2-T07; B5-2-R10 / B5-2-T10

[answers](answers.md#b5-2-e06) · [explanations](explanations.md#b5-2-e06) · [evidence](evidence.md#b5-2-e06) · [reproduction](reproduction.md#b5-2-e06) · [expert-qa](expert-qa.md#b5-2-e06)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E07

**공식 질의:** 커밋 저장소/브랜치/HEAD/사용자 정보를 어떤 구조로 분리했고, 각 책임을 설명할 수 있는가?

**핵심 답변**

커밋 맵은 ID에서 노드를, 브랜치 맵은 이름에서 끝 커밋을 찾는다. HEAD는 활성 브랜치 이름이다.

**학습:** 2·3·4장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R02 / B5-2-T02; B5-2-R05 / B5-2-T05

[answers](answers.md#b5-2-e07) · [explanations](explanations.md#b5-2-e07) · [evidence](evidence.md#b5-2-e07) · [reproduction](reproduction.md#b5-2-e07) · [expert-qa](expert-qa.md#b5-2-e07)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E08

**공식 질의:** 커밋 hash로 빠르게 조회하기 위해 어떤 키-값 구조를 사용했고, 중복/충돌을 어떻게 방지했는지 설명할 수 있는가?

**핵심 답변**

ID를 키로 쓰는 사전에서 커밋을 평균 O(1)에 찾는다. 새 ID는 카운터와 중복 검사로 정한다.

**학습:** 3장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R02 / B5-2-T02

[answers](answers.md#b5-2-e08) · [explanations](explanations.md#b5-2-e08) · [evidence](evidence.md#b5-2-e08) · [reproduction](reproduction.md#b5-2-e08) · [expert-qa](expert-qa.md#b5-2-e08)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E09

**공식 질의:** 커밋이 추가될 때 역색인(author/keyword)을 어떤 시점에, 어떤 방식으로 갱신하도록 설계했는지 설명할 수 있는가?

**핵심 답변**

커밋을 추가할 때 작성자와 메시지 토큰을 색인한다.

**학습:** 4·8장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R03 / B5-2-T03; B5-2-R05 / B5-2-T05

[answers](answers.md#b5-2-e09) · [explanations](explanations.md#b5-2-e09) · [evidence](evidence.md#b5-2-e09) · [reproduction](reproduction.md#b5-2-e09) · [expert-qa](expert-qa.md#b5-2-e09)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E10

**공식 질의:** `LOG`, `PATH`, `ANCESTORS`에서 사용하는 그래프 탐색 로직을 어떻게 재사용 가능하게 구성했는지 설명할 수 있는가?

**핵심 답변**

세 명령은 동일한 커밋 맵을 쓰며 LOG와 PATH는 역방향 자식 인덱스를 공유한다.

**학습:** 5·6·7장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R06 / B5-2-T06; B5-2-R08 / B5-2-T08; B5-2-R09 / B5-2-T09

[answers](answers.md#b5-2-e10) · [explanations](explanations.md#b5-2-e10) · [evidence](evidence.md#b5-2-e10) · [reproduction](reproduction.md#b5-2-e10) · [expert-qa](expert-qa.md#b5-2-e10)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E11

**공식 질의:** 주요 함수/클래스에 docstring/주석을 어떤 기준으로 작성했는지 설명할 수 있는가?

**핵심 답변**

문서 문자열에는 함수 계약을 적고, 필요한 곳에 알고리즘의 선택 이유를 주석으로 남겼다.

**학습:** 2·3·13장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R11 / B5-2-T11

[answers](answers.md#b5-2-e11) · [explanations](explanations.md#b5-2-e11) · [evidence](evidence.md#b5-2-e11) · [reproduction](reproduction.md#b5-2-e11) · [expert-qa](expert-qa.md#b5-2-e11)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E12

**공식 질의:** 커밋 그래프가 왜 DAG여야 하는지, 사이클이 생기면 어떤 문제가 발생하는지 설명할 수 있는가?

**핵심 답변**

자식은 이미 저장된 부모만 가리키므로 부모로 갈 때마다 생성 순서가 앞서고 사이클이 생길 수 없다.

**학습:** 3·5장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R02 / B5-2-T02

[answers](answers.md#b5-2-e12) · [explanations](explanations.md#b5-2-e12) · [evidence](evidence.md#b5-2-e12) · [reproduction](reproduction.md#b5-2-e12) · [expert-qa](expert-qa.md#b5-2-e12)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E13

**공식 질의:** `LOG`에서 “부모가 먼저” 조건을 만족시키기 위해 어떤 접근(예: 위상 정렬 성격의 출력)을 적용했는지 설명할 수 있는가?

**핵심 답변**

위상 정렬에서 남은 부모가 0개인 커밋만 출력 대기열로 옮긴다.

**학습:** 5장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R06 / B5-2-T06

[answers](answers.md#b5-2-e13) · [explanations](explanations.md#b5-2-e13) · [evidence](evidence.md#b5-2-e13) · [reproduction](reproduction.md#b5-2-e13) · [expert-qa](expert-qa.md#b5-2-e13)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E14

**공식 질의:** `PATH`에서 최단 경로를 찾기 위해 어떤 알고리즘(예: BFS)을 선택했고, 간선을 무방향으로 정의한 이유를 설명할 수 있는가?

**핵심 답변**

모든 간선의 비용이 1이므로 BFS 단계가 최소 간선 수다. 부모와 자식으로 모두 이동해 분기 사이 경로를 찾는다.

**학습:** 6장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R08 / B5-2-T08

[answers](answers.md#b5-2-e14) · [explanations](explanations.md#b5-2-e14) · [evidence](evidence.md#b5-2-e14) · [reproduction](reproduction.md#b5-2-e14) · [expert-qa](expert-qa.md#b5-2-e14)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E15

**공식 질의:** 정렬 알고리즘의 평균/최악 시간복잡도와 안정 정렬 여부를 설명할 수 있는가?

**핵심 답변**

직접 작성한 병합 정렬은 평균·최악 O(n log n)이고 안정적이다.

**학습:** 9·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R04 / B5-2-T04; B5-2-R07 / B5-2-T07

[answers](answers.md#b5-2-e15) · [explanations](explanations.md#b5-2-e15) · [evidence](evidence.md#b5-2-e15) · [reproduction](reproduction.md#b5-2-e15) · [expert-qa](expert-qa.md#b5-2-e15)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E16

**공식 질의:** 역색인이 순회 검색보다 빠른 이유를, 자료구조/시간복잡도 관점에서 설명할 수 있는가?

**핵심 답변**

사전에서 곧바로 색인 후보를 얻으며, 단일 토큰의 조회·결과 조립은 평균 O(1+k)이다.

**학습:** 8·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R03 / B5-2-T03; B5-2-R10 / B5-2-T10

[answers](answers.md#b5-2-e16) · [explanations](explanations.md#b5-2-e16) · [evidence](evidence.md#b5-2-e16) · [reproduction](reproduction.md#b5-2-e16) · [expert-qa](expert-qa.md#b5-2-e16)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E17

**공식 질의:** 커밋 수가 10배 늘어났을 때 병목이 될 지점을 예측하고, 개선 방향(자료구조/알고리즘)을 설명할 수 있는가?

**핵심 답변**

100개에서 1,000개로 늘리자 전체 로그·PATH·날짜 정렬의 측정 시간이 증가했다.

**학습:** 3·6·8·9·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R02 / B5-2-T02; B5-2-R03 / B5-2-T03; B5-2-R04 / B5-2-T04; B5-2-R08 / B5-2-T08

[answers](answers.md#b5-2-e17) · [explanations](explanations.md#b5-2-e17) · [evidence](evidence.md#b5-2-e17) · [reproduction](reproduction.md#b5-2-e17) · [expert-qa](expert-qa.md#b5-2-e17)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E18

**공식 질의:** `PATH`의 간선 정의를 “부모 방향만 허용”으로 바꾸면 결과가 어떻게 달라지고, 구현은 무엇을 바꿔야 하는지 설명할 수 있는가?

**핵심 답변**

부모 방향만 허용하면 두 형제 사이의 L→P→R 경로에서 P→R 단계가 사라진다.

**학습:** 6·7장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R08 / B5-2-T08

[answers](answers.md#b5-2-e18) · [explanations](explanations.md#b5-2-e18) · [evidence](evidence.md#b5-2-e18) · [reproduction](reproduction.md#b5-2-e18) · [expert-qa](expert-qa.md#b5-2-e18)

**상태**

현재 기능의 로컬 근거 VERIFIED. 조건 변경 답변은 REFERENCE. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E19

**공식 질의:** `LOG --sort-by=author` 요구사항이 “부모-자식 선후도 유지”로 강화된다면, 어떤 전략으로 해결할지 설명할 수 있는가?

**핵심 답변**

사용 가능한 커밋 중 작성자 이름이 가장 앞서는 것을 선택하는 위상 정렬을 쓸 수 있다.

**학습:** 5·9장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R04 / B5-2-T04; B5-2-R06 / B5-2-T06; B5-2-R07 / B5-2-T07

[answers](answers.md#b5-2-e19) · [explanations](explanations.md#b5-2-e19) · [evidence](evidence.md#b5-2-e19) · [reproduction](reproduction.md#b5-2-e19) · [expert-qa](expert-qa.md#b5-2-e19)

**상태**

현재 기능의 로컬 근거 VERIFIED. 조건 변경 답변은 REFERENCE. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E20

**공식 질의:** 해시 생성 방식을 카운터 기반 ↔ 난수 기반으로 바꿀 때 테스트/재현성/디버깅에 미치는 영향을 설명할 수 있는가?

**핵심 답변**

카운터는 명령 순서가 같으면 ID가 재현된다. 난수 방식은 충돌 검사와 시험용 결정적 생성기가 필요하다.

**학습:** 3·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R02 / B5-2-T02

[answers](answers.md#b5-2-e20) · [explanations](explanations.md#b5-2-e20) · [evidence](evidence.md#b5-2-e20) · [reproduction](reproduction.md#b5-2-e20) · [expert-qa](expert-qa.md#b5-2-e20)

**상태**

현재 기능의 로컬 근거 VERIFIED. 조건 변경 답변은 REFERENCE. 학습자 직접 수행 NOT_VERIFIED.
