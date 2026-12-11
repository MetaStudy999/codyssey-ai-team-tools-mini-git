# B5-2 모의 평가 계획

정답을 먼저 제시하지 않는다. 사용자 직접 답변·시연 및 추가 질문, 실제 독립 평가 역할 유무를 기록한다. 10~30초 핵심, 1~3분 상세, 30초 재현 시작은 훈련 목표. 실제 수행·점수 없음.

[공식 평가](criteria.md) · [추적표](traceability.md) · [평가 현장 안내](EVALUATION_GUIDE.md). 사전 설계 DRAFTED, 실제 시험 NOT_VERIFIED.

- B5-2-E01: `INIT <user_name>` 실행 후 `main` 브랜치/HEAD/현재 사용자 설정이 정상적으로 초기화되어 있는가? — 추가: 최초 커밋의 부모는? — [reproduction](reproduction.md#b5-2-e01) — 미실시
- B5-2-E02: `BRANCH <name>` 생성 후 `SWITCH <name>`로 전환되며, 이후 `COMMIT`이 해당 브랜치에 반영되는가? — 추가: 브랜치 생성 시 커밋 복제? — [reproduction](reproduction.md#b5-2-e02) — 미실시
- B5-2-E03: `LOG`가 “부모 커밋이 자식 커밋보다 먼저” 출력되도록 동작하는가? — 추가: 부모가 같은 두 자식 간 순서는? — [reproduction](reproduction.md#b5-2-e03) — 미실시
- B5-2-E04: `PATH <a> <b>`가 경로가 있으면 최단 경로를, 없으면 `No path`를 출력하는가? — 추가: 일반 DFS로도 최단 보장? — [reproduction](reproduction.md#b5-2-e04) — 미실시
- B5-2-E05: `ANCESTORS <hash>`가 모든 조상을 빠짐없이 출력하는가? — 추가: 자기 자신은 조상인가? — [reproduction](reproduction.md#b5-2-e05) — 미실시
- B5-2-E06: `SEARCH <keyword>` / `SEARCH --author=<name>` / `LOG --sort-by=date|author`가 요구사항대로 동작하는가? — 추가: 검색 토큰 정규화는? — [reproduction](reproduction.md#b5-2-e06) — 미실시
- B5-2-E07: 커밋 저장소/브랜치/HEAD/사용자 정보를 어떤 구조로 분리했고, 각 책임을 설명할 수 있는가? — 추가: HEAD가 반드시 커밋 hash만인가? — [reproduction](reproduction.md#b5-2-e07) — 미실시
- B5-2-E08: 커밋 hash로 빠르게 조회하기 위해 어떤 키-값 구조를 사용했고, 중복/충돌을 어떻게 방지했는지 설명할 수 있는가? — 추가: 카운터를 써도 되나? — [reproduction](reproduction.md#b5-2-e08) — 미실시
- B5-2-E09: 커밋이 추가될 때 역색인(author/keyword)을 어떤 시점에, 어떤 방식으로 갱신하도록 설계했는지 설명할 수 있는가? — 추가: 검색 때 전체 커밋을 읽어야 하나? — [reproduction](reproduction.md#b5-2-e09) — 미실시
- B5-2-E10: `LOG`, `PATH`, `ANCESTORS`에서 사용하는 그래프 탐색 로직을 어떻게 재사용 가능하게 구성했는지 설명할 수 있는가? — 추가: 세 기능이 같은 방향을 쓰나? — [reproduction](reproduction.md#b5-2-e10) — 미실시
- B5-2-E11: 주요 함수/클래스에 docstring/주석을 어떤 기준으로 작성했는지 설명할 수 있는가? — 추가: 모든 줄에 주석이 필요? — [reproduction](reproduction.md#b5-2-e11) — 미실시
- B5-2-E12: 커밋 그래프가 왜 DAG여야 하는지, 사이클이 생기면 어떤 문제가 발생하는지 설명할 수 있는가? — 추가: 사이클이 있으면? — [reproduction](reproduction.md#b5-2-e12) — 미실시
- B5-2-E13: `LOG`에서 “부모가 먼저” 조건을 만족시키기 위해 어떤 접근(예: 위상 정렬 성격의 출력)을 적용했는지 설명할 수 있는가? — 추가: 시간만 정렬하면? — [reproduction](reproduction.md#b5-2-e13) — 미실시
- B5-2-E14: `PATH`에서 최단 경로를 찾기 위해 어떤 알고리즘(예: BFS)을 선택했고, 간선을 무방향으로 정의한 이유를 설명할 수 있는가? — 추가: 시간복잡도? — [reproduction](reproduction.md#b5-2-e14) — 미실시
- B5-2-E15: 정렬 알고리즘의 평균/최악 시간복잡도와 안정 정렬 여부를 설명할 수 있는가? — 추가: 안정 정렬이란? — [reproduction](reproduction.md#b5-2-e15) — 미실시
- B5-2-E16: 역색인이 순회 검색보다 빠른 이유를, 자료구조/시간복잡도 관점에서 설명할 수 있는가? — 추가: 모든 키워드가 모든 커밋에 있으면? — [reproduction](reproduction.md#b5-2-e16) — 미실시
- B5-2-E17: 커밋 수가 10배 늘어났을 때 병목이 될 지점을 예측하고, 개선 방향(자료구조/알고리즘)을 설명할 수 있는가? — 추가: 항상 10배 느려지나? — [reproduction](reproduction.md#b5-2-e17) — 미실시
- B5-2-E18: `PATH`의 간선 정의를 “부모 방향만 허용”으로 바꾸면 결과가 어떻게 달라지고, 구현은 무엇을 바꿔야 하는지 설명할 수 있는가? — 추가: 이것이 ANCESTORS와 같은가? — [reproduction](reproduction.md#b5-2-e18) — 미실시
- B5-2-E19: `LOG --sort-by=author` 요구사항이 “부모-자식 선후도 유지”로 강화된다면, 어떤 전략으로 해결할지 설명할 수 있는가? — 추가: 모든 작성자 순서를 만족할 수 있나? — [reproduction](reproduction.md#b5-2-e19) — 미실시
- B5-2-E20: 해시 생성 방식을 카운터 기반 ↔ 난수 기반으로 바꿀 때 테스트/재현성/디버깅에 미치는 영향을 설명할 수 있는가? — 추가: 난수 자체가 유일성을 보장하나? — [reproduction](reproduction.md#b5-2-e20) — 미실시
