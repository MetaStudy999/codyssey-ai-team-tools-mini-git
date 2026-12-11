# B5-2 실전 평가 현장 안내

공식 ID로 검색하여 핵심 답변 → 기술 설명 → 근거 → 재현 → 심화 순으로 확인한다. 실제 근거 없는 항목은 미검증이라고 답한다.

[공식 평가](criteria.md) · [추적표](traceability.md) · [평가 현장 안내](EVALUATION_GUIDE.md). 사전 설계 DRAFTED, 실제 시험 NOT_VERIFIED.

## 사전 점검

Python 3.10 이상, 실행 진입점·현재 커밋 확인 후 새 메모리 세션과 가상 데이터 사용. sorted()/list.sort() 등 표준 정렬 API 및 그래프 전용 라이브러리 금지. 실제 실행 코드는 미확인.
코드/증거 검색 10초, 재현 시작 30초는 자체 훈련 목표이다. 실제 hash를 사용하고 테스트 그래프를 미리 준비한다. 실패 시 입력·로그 보존, 새 세션으로 복구. 실제 확보한 대체 캡처만 사용한다.

[체크리스트](checklist.md) · [모의 평가](rehearsal.md)

## B5-2-E01

**공식 질의:** `INIT <user_name>` 실행 후 `main` 브랜치/HEAD/현재 사용자 설정이 정상적으로 초기화되어 있는가?

**핵심 답변 초안:** INIT은 저장소를 초기화하고 main 브랜치와 활성 HEAD, 현재 작성자를 설정한다. 최초 커밋 전 HEAD는 빈 커밋 참조 상태로 설계할 수 있다.

**학습:** 3·4·10장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R05 / B5-2-T05

[answers](answers.md#b5-2-e01) · [explanations](explanations.md#b5-2-e01) · [evidence](evidence.md#b5-2-e01) · [reproduction](reproduction.md#b5-2-e01) · [expert-qa](expert-qa.md#b5-2-e01)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E02

**공식 질의:** `BRANCH <name>` 생성 후 `SWITCH <name>`로 전환되며, 이후 `COMMIT`이 해당 브랜치에 반영되는가?

**핵심 답변 초안:** BRANCH는 현재 커밋을 가리키는 새 참조를 만들고 SWITCH는 활성 브랜치를 변경한다. COMMIT은 활성 브랜치의 끝을 전진시킨다.

**학습:** 3·4장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R05 / B5-2-T05

[answers](answers.md#b5-2-e02) · [explanations](explanations.md#b5-2-e02) · [evidence](evidence.md#b5-2-e02) · [reproduction](reproduction.md#b5-2-e02) · [expert-qa](expert-qa.md#b5-2-e02)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E03

**공식 질의:** `LOG`가 “부모 커밋이 자식 커밋보다 먼저” 출력되도록 동작하는가?

**핵심 답변 초안:** 기본 LOG는 시간 역순이 아니라 부모가 자식보다 먼저 나타나는 위상 순서를 보장해야 한다.

**학습:** 5·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R06 / B5-2-T06

[answers](answers.md#b5-2-e03) · [explanations](explanations.md#b5-2-e03) · [evidence](evidence.md#b5-2-e03) · [reproduction](reproduction.md#b5-2-e03) · [expert-qa](expert-qa.md#b5-2-e03)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E04

**공식 질의:** `PATH <a> <b>`가 경로가 있으면 최단 경로를, 없으면 `No path`를 출력하는가?

**핵심 답변 초안:** 커밋-부모 간선을 무방향으로 보고 너비 우선 탐색(BFS)으로 간선 수 최소 경로를 찾는다. 동률은 경로 문자열의 사전순 최소를 선택하고 경로가 없으면 No path를 반환한다.

**학습:** 6·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R08 / B5-2-T08

[answers](answers.md#b5-2-e04) · [explanations](explanations.md#b5-2-e04) · [evidence](evidence.md#b5-2-e04) · [reproduction](reproduction.md#b5-2-e04) · [expert-qa](expert-qa.md#b5-2-e04)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E05

**공식 질의:** `ANCESTORS <hash>`가 모든 조상을 빠짐없이 출력하는가?

**핵심 답변 초안:** 조상은 커밋에서 부모 방향으로 도달 가능한 모든 노드다. 방문 집합으로 중복을 피하고 탐색을 마칠 때까지 수집한다.

**학습:** 7·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R09 / B5-2-T09

[answers](answers.md#b5-2-e05) · [explanations](explanations.md#b5-2-e05) · [evidence](evidence.md#b5-2-e05) · [reproduction](reproduction.md#b5-2-e05) · [expert-qa](expert-qa.md#b5-2-e05)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E06

**공식 질의:** `SEARCH <keyword>` / `SEARCH --author=<name>` / `LOG --sort-by=date|author`가 요구사항대로 동작하는가?

**핵심 답변 초안:** SEARCH는 keyword/author 역색인에서 후보를 얻고 옵션 LOG는 timestamp 또는 author 기준으로 직접 정렬한다. 기본 LOG와 구분한다.

**학습:** 8·9·10·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R03 / B5-2-T03; B5-2-R07 / B5-2-T07; B5-2-R10 / B5-2-T10

[answers](answers.md#b5-2-e06) · [explanations](explanations.md#b5-2-e06) · [evidence](evidence.md#b5-2-e06) · [reproduction](reproduction.md#b5-2-e06) · [expert-qa](expert-qa.md#b5-2-e06)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E07

**공식 질의:** 커밋 저장소/브랜치/HEAD/사용자 정보를 어떤 구조로 분리했고, 각 책임을 설명할 수 있는가?

**핵심 답변 초안:** 커밋 저장소는 hash→노드, 브랜치는 이름→커밋 참조, HEAD는 현재 브랜치/끝을 식별하고 현재 사용자는 author를 제공하도록 책임을 분리하는 설계를 제안한다.

**학습:** 2·3·4장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R02 / B5-2-T02; B5-2-R05 / B5-2-T05

[answers](answers.md#b5-2-e07) · [explanations](explanations.md#b5-2-e07) · [evidence](evidence.md#b5-2-e07) · [reproduction](reproduction.md#b5-2-e07) · [expert-qa](expert-qa.md#b5-2-e07)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E08

**공식 질의:** 커밋 hash로 빠르게 조회하기 위해 어떤 키-값 구조를 사용했고, 중복/충돌을 어떻게 방지했는지 설명할 수 있는가?

**핵심 답변 초안:** hash→커밋 사전을 쓰면 평균적으로 빠른 조회가 가능하다. 카운터 또는 난수 등 선택한 방식에서 세션 내 중복 방지를 명시한다.

**학습:** 3장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R02 / B5-2-T02

[answers](answers.md#b5-2-e08) · [explanations](explanations.md#b5-2-e08) · [evidence](evidence.md#b5-2-e08) · [reproduction](reproduction.md#b5-2-e08) · [expert-qa](expert-qa.md#b5-2-e08)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E09

**공식 질의:** 커밋이 추가될 때 역색인(author/keyword)을 어떤 시점에, 어떤 방식으로 갱신하도록 설계했는지 설명할 수 있는가?

**핵심 답변 초안:** 커밋 생성 시 메시지 토큰과 작성자를 인덱스에 추가한다. 동일 키워드 반복은 같은 커밋 후보 중복을 방지한다.

**학습:** 4·8장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R03 / B5-2-T03; B5-2-R05 / B5-2-T05

[answers](answers.md#b5-2-e09) · [explanations](explanations.md#b5-2-e09) · [evidence](evidence.md#b5-2-e09) · [reproduction](reproduction.md#b5-2-e09) · [expert-qa](expert-qa.md#b5-2-e09)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E10

**공식 질의:** `LOG`, `PATH`, `ANCESTORS`에서 사용하는 그래프 탐색 로직을 어떻게 재사용 가능하게 구성했는지 설명할 수 있는가?

**핵심 답변 초안:** 커밋 저장소 접근과 이웃 조회를 재사용 가능한 함수로 분리하고 LOG는 선후 제약, PATH는 무방향, ANCESTORS는 부모 방향 탐색을 각각 적용한다.

**학습:** 5·6·7장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R06 / B5-2-T06; B5-2-R08 / B5-2-T08; B5-2-R09 / B5-2-T09

[answers](answers.md#b5-2-e10) · [explanations](explanations.md#b5-2-e10) · [evidence](evidence.md#b5-2-e10) · [reproduction](reproduction.md#b5-2-e10) · [expert-qa](expert-qa.md#b5-2-e10)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E11

**공식 질의:** 주요 함수/클래스에 docstring/주석을 어떤 기준으로 작성했는지 설명할 수 있는가?

**핵심 답변 초안:** 주요 함수의 입력·출력·제약·부작용과 핵심 알고리즘 판단을 문서 문자열(docstring)이나 주석으로 남긴다. 코드가 바뀌면 함께 갱신한다.

**학습:** 2·3·13장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R11 / B5-2-T11

[answers](answers.md#b5-2-e11) · [explanations](explanations.md#b5-2-e11) · [evidence](evidence.md#b5-2-e11) · [reproduction](reproduction.md#b5-2-e11) · [expert-qa](expert-qa.md#b5-2-e11)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E12

**공식 질의:** 커밋 그래프가 왜 DAG여야 하는지, 사이클이 생기면 어떤 문제가 발생하는지 설명할 수 있는가?

**핵심 답변 초안:** 커밋은 이전 커밋을 부모로 가리킨다. 방향성 비순환 그래프(DAG)는 순환이 없어 부모 이력을 일관되게 탐색하고 위상 순서를 만들 수 있다.

**학습:** 3·5장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R02 / B5-2-T02

[answers](answers.md#b5-2-e12) · [explanations](explanations.md#b5-2-e12) · [evidence](evidence.md#b5-2-e12) · [reproduction](reproduction.md#b5-2-e12) · [expert-qa](expert-qa.md#b5-2-e12)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E13

**공식 질의:** `LOG`에서 “부모가 먼저” 조건을 만족시키기 위해 어떤 접근(예: 위상 정렬 성격의 출력)을 적용했는지 설명할 수 있는가?

**핵심 답변 초안:** 부모가 먼저 출력되도록 부모→자식 기준 진입 차수를 이용한 위상 정렬 또는 부모 우선 방문을 제안한다. 실제 채택 알고리즘을 이후 코드로 확정한다.

**학습:** 5장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R06 / B5-2-T06

[answers](answers.md#b5-2-e13) · [explanations](explanations.md#b5-2-e13) · [evidence](evidence.md#b5-2-e13) · [reproduction](reproduction.md#b5-2-e13) · [expert-qa](expert-qa.md#b5-2-e13)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E14

**공식 질의:** `PATH`에서 최단 경로를 찾기 위해 어떤 알고리즘(예: BFS)을 선택했고, 간선을 무방향으로 정의한 이유를 설명할 수 있는가?

**핵심 답변 초안:** BFS는 무가중치 그래프에서 깊이별로 방문해 간선 수 최소 경로를 찾는다. 미션은 부모/자식 양방향 연결을 요구하므로 무방향 이웃을 구성한다.

**학습:** 6장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R08 / B5-2-T08

[answers](answers.md#b5-2-e14) · [explanations](explanations.md#b5-2-e14) · [evidence](evidence.md#b5-2-e14) · [reproduction](reproduction.md#b5-2-e14) · [expert-qa](expert-qa.md#b5-2-e14)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E15

**공식 질의:** 정렬 알고리즘의 평균/최악 시간복잡도와 안정 정렬 여부를 설명할 수 있는가?

**핵심 답변 초안:** 직접 구현한 정렬의 평균/최악 및 안정성을 실제 알고리즘에 따라 설명한다. 예를 들어 병합 정렬은 보통 O(n log n)이며 동률에서 왼쪽을 먼저 선택하면 안정적이다. 채택은 미정이다.

**학습:** 9·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R04 / B5-2-T04; B5-2-R07 / B5-2-T07

[answers](answers.md#b5-2-e15) · [explanations](explanations.md#b5-2-e15) · [evidence](evidence.md#b5-2-e15) · [reproduction](reproduction.md#b5-2-e15) · [expert-qa](expert-qa.md#b5-2-e15)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E16

**공식 질의:** 역색인이 순회 검색보다 빠른 이유를, 자료구조/시간복잡도 관점에서 설명할 수 있는가?

**핵심 답변 초안:** 역색인은 토큰/작성자에서 커밋 목록으로 바로 접근해 전체 메시지 순회를 줄인다. 후보가 많으면 출력 비용은 남고 저장·갱신 비용을 부담한다.

**학습:** 8·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R03 / B5-2-T03; B5-2-R10 / B5-2-T10

[answers](answers.md#b5-2-e16) · [explanations](explanations.md#b5-2-e16) · [evidence](evidence.md#b5-2-e16) · [reproduction](reproduction.md#b5-2-e16) · [expert-qa](expert-qa.md#b5-2-e16)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E17

**공식 질의:** 커밋 수가 10배 늘어났을 때 병목이 될 지점을 예측하고, 개선 방향(자료구조/알고리즘)을 설명할 수 있는가?

**핵심 답변 초안:** 커밋 수가 10배 늘면 전체 로그/정렬, 그래프 탐색, 인덱스 메모리 등이 병목 후보이다. 실제 입력과 측정으로 판단하고 인접 구조·인덱스·정렬 전략을 개선한다.

**학습:** 3·6·8·9·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R02 / B5-2-T02; B5-2-R03 / B5-2-T03; B5-2-R04 / B5-2-T04; B5-2-R08 / B5-2-T08

[answers](answers.md#b5-2-e17) · [explanations](explanations.md#b5-2-e17) · [evidence](evidence.md#b5-2-e17) · [reproduction](reproduction.md#b5-2-e17) · [expert-qa](expert-qa.md#b5-2-e17)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E18

**공식 질의:** `PATH`의 간선 정의를 “부모 방향만 허용”으로 바꾸면 결과가 어떻게 달라지고, 구현은 무엇을 바꿔야 하는지 설명할 수 있는가?

**핵심 답변 초안:** 부모 방향만 허용하면 후손이나 형제 브랜치로 가는 경로가 사라질 수 있다. 인접 노드 구성에서 자식 간선을 제외하고 같은 BFS 원리를 적용한다.

**학습:** 6·7장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R08 / B5-2-T08

[answers](answers.md#b5-2-e18) · [explanations](explanations.md#b5-2-e18) · [evidence](evidence.md#b5-2-e18) · [reproduction](reproduction.md#b5-2-e18) · [expert-qa](expert-qa.md#b5-2-e18)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E19

**공식 질의:** `LOG --sort-by=author` 요구사항이 “부모-자식 선후도 유지”로 강화된다면, 어떤 전략으로 해결할지 설명할 수 있는가?

**핵심 답변 초안:** 부모 선후를 유지하면서 author 정렬을 강화한다면 위상 정렬에서 현재 진입 차수 0인 후보 중 author 기준 우선순위를 적용한다. 모든 노드를 자유롭게 정렬하는 것은 아니다.

**학습:** 5·9장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R04 / B5-2-T04; B5-2-R06 / B5-2-T06; B5-2-R07 / B5-2-T07

[answers](answers.md#b5-2-e19) · [explanations](explanations.md#b5-2-e19) · [evidence](evidence.md#b5-2-e19) · [reproduction](reproduction.md#b5-2-e19) · [expert-qa](expert-qa.md#b5-2-e19)

**상태:** DRAFTED / NOT_VERIFIED.

## B5-2-E20

**공식 질의:** 해시 생성 방식을 카운터 기반 ↔ 난수 기반으로 바꿀 때 테스트/재현성/디버깅에 미치는 영향을 설명할 수 있는가?

**핵심 답변 초안:** 카운터는 재현과 디버깅이 쉽고 난수는 예측이 어렵다. 난수 방식도 유일성 검사 또는 충돌 재생성이 필요하며 시험은 결정적 ID 주입/seed 등으로 재현성을 확보한다.

**학습:** 3·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R02 / B5-2-T02

[answers](answers.md#b5-2-e20) · [explanations](explanations.md#b5-2-e20) · [evidence](evidence.md#b5-2-e20) · [reproduction](reproduction.md#b5-2-e20) · [expert-qa](expert-qa.md#b5-2-e20)

**상태:** DRAFTED / NOT_VERIFIED.
