# B5-2 학습자 재현·설명 체크리스트

학습자가 직접 확인한 칸을 표시한다. 기술 검증은 기존 로컬 기록에 있으며, 이 체크리스트의 직접 재현·설명과 독립 모의 평가는 현재 `NOT_VERIFIED`다.

먼저 [모의 평가 질문](rehearsal.md)을 읽고 자료를 닫은 뒤 자기 말로 답한다. 이어서 저장소 루트에서 문항에 연결된 기존 시험 명령이나 CLI 시연을 필요한 만큼 실행한다. 기록은 실행 환경·입력·출력 또는 설명 메모를 남긴 뒤 체크한다.

[공식 평가](criteria.md) · [평가 추적표](traceability.md) · [CLI 시연](../presentation/demo.md) · [기술 검증 기록](../progress.md#단계-08-후속-평가-근거)

## B5-2-E01

- [ ] 새 프로세스에서 `INIT`을 실행해 main과 작성자 출력을 확인하고, 초기 상태 시험에서 첫 커밋의 부모 수를 확인했다.
- [ ] 첫 커밋 전 HEAD가 가리키는 대상과 브랜치 끝 값을 구분해 설명했다.

[모의 질문](rehearsal.md#b5-2-e01) · [재현](reproduction.md#b5-2-e01) · [답변](answers.md#b5-2-e01) · [설명](explanations.md#b5-2-e01) · [실제 근거](evidence.md#b5-2-e01)

## B5-2-E02

- [ ] 공통 루트에서 feature를 만든 뒤 양쪽 브랜치에 각각 커밋하고 출력의 브랜치·ID를 기록했다.
- [ ] 브랜치 생성 이후 활성 브랜치의 끝만 옮기는 과정을 부모 링크로 설명했다.

[모의 질문](rehearsal.md#b5-2-e02) · [재현](reproduction.md#b5-2-e02) · [답변](answers.md#b5-2-e02) · [설명](explanations.md#b5-2-e02) · [실제 근거](evidence.md#b5-2-e02)

## B5-2-E03

- [ ] 분기와 독립 루트가 포함된 기본 로그에서 공통 부모가 두 자식보다 앞인지 확인했다.
- [ ] 형제 사이의 출력 순서와 부모-자식 선후 조건을 구분해 설명했다.

[모의 질문](rehearsal.md#b5-2-e03) · [재현](reproduction.md#b5-2-e03) · [답변](answers.md#b5-2-e03) · [설명](explanations.md#b5-2-e03) · [실제 근거](evidence.md#b5-2-e03)

## B5-2-E04

- [ ] 형제 브랜치의 연결 경로와 독립 루트의 `No path`를 재현하고 동률 시험을 확인했다.
- [ ] 최단 경로의 간선 수와 사전순 동률 기준을 한 예로 설명했다.

[모의 질문](rehearsal.md#b5-2-e04) · [재현](reproduction.md#b5-2-e04) · [답변](answers.md#b5-2-e04) · [설명](explanations.md#b5-2-e04) · [실제 근거](evidence.md#b5-2-e04)

## B5-2-E05

- [ ] `ANCESTORS` 출력과 다중 부모 시험을 대조해 공통 조상이 한 번만 포함되는지 확인했다.
- [ ] 스택과 방문 집합으로 시작점 제외 및 중복 방지를 설명했다.

[모의 질문](rehearsal.md#b5-2-e05) · [재현](reproduction.md#b5-2-e05) · [답변](answers.md#b5-2-e05) · [설명](explanations.md#b5-2-e05) · [실제 근거](evidence.md#b5-2-e05)

## B5-2-E06

- [ ] 키워드·작성자 검색과 두 정렬 옵션을 재현하고 서로 다른 날짜·작성자를 쓰는 시험을 확인했다.
- [ ] 검색 토큰 규칙, 작성자 일치 조건, 각각의 정렬 키를 설명했다.

[모의 질문](rehearsal.md#b5-2-e06) · [재현](reproduction.md#b5-2-e06) · [답변](answers.md#b5-2-e06) · [설명](explanations.md#b5-2-e06) · [실제 근거](evidence.md#b5-2-e06)

## B5-2-E07

- [ ] `Repository`에서 커밋 맵, 브랜치 끝, HEAD, 현재 작성자를 찾고 초기화·분기 시험과 대조했다.
- [ ] 각 필드의 책임과 HEAD에서 활성 브랜치 끝까지의 조회 순서를 설명했다.

[모의 질문](rehearsal.md#b5-2-e07) · [재현](reproduction.md#b5-2-e07) · [답변](answers.md#b5-2-e07) · [설명](explanations.md#b5-2-e07) · [실제 근거](evidence.md#b5-2-e07)

## B5-2-E08

- [ ] ID 충돌 주입 시험과 재초기화 시험으로 기존 커밋 보존과 ID 연속성을 확인했다.
- [ ] 사전 조회와 카운터 증가·중복 검사 과정이 유일성을 보장하는 이유를 설명했다.

[모의 질문](rehearsal.md#b5-2-e08) · [재현](reproduction.md#b5-2-e08) · [답변](answers.md#b5-2-e08) · [설명](explanations.md#b5-2-e08) · [실제 근거](evidence.md#b5-2-e08)

## B5-2-E09

- [ ] 반복 키워드가 든 커밋의 색인 시험과 잘못된 부모 등록 뒤의 상태 보존을 확인했다.
- [ ] `COMMIT`에서 색인을 갱신하는 시점과 토큰 중복을 제거하는 방법을 설명했다.

[모의 질문](rehearsal.md#b5-2-e09) · [재현](reproduction.md#b5-2-e09) · [답변](answers.md#b5-2-e09) · [설명](explanations.md#b5-2-e09) · [실제 근거](evidence.md#b5-2-e09)

## B5-2-E10

- [ ] 같은 세션에서 LOG·PATH·ANCESTORS를 재현하고 세 명령의 `repo.commits` 참조를 찾았다.
- [ ] 자식 인덱스를 어디에서 공유하며 각 명령이 어떤 방향의 간선을 쓰는지 설명했다.

[모의 질문](rehearsal.md#b5-2-e10) · [재현](reproduction.md#b5-2-e10) · [답변](answers.md#b5-2-e10) · [설명](explanations.md#b5-2-e10) · [실제 근거](evidence.md#b5-2-e10)

## B5-2-E11

- [ ] `Repository.add_commit`·`shortest_path`의 문서 문자열과 동률 비교 주석을 코드 동작과 대조했다.
- [ ] 계약을 문서 문자열로 적는 경우와 알고리즘의 이유를 주석으로 적는 경우를 설명했다.

[모의 질문](rehearsal.md#b5-2-e11) · [재현](reproduction.md#b5-2-e11) · [답변](answers.md#b5-2-e11) · [설명](explanations.md#b5-2-e11) · [실제 근거](evidence.md#b5-2-e11)

## B5-2-E12

- [ ] 잘못된 부모 참조와 순환 그래프를 사용한 시험의 검사 지점을 확인했다.
- [ ] 기존 커밋만 부모로 허용하는 불변 조건과 순환 시 위상 정렬이 막히는 이유를 설명했다.

[모의 질문](rehearsal.md#b5-2-e12) · [재현](reproduction.md#b5-2-e12) · [답변](answers.md#b5-2-e12) · [설명](explanations.md#b5-2-e12) · [실제 근거](evidence.md#b5-2-e12)

## B5-2-E13

- [ ] 순서를 뒤집은 다중 부모 그래프에서 모든 부모의 출력 위치가 자식보다 앞인지 확인했다.
- [ ] 남은 부모 수가 0인 노드가 대기열에 들어가는 과정을 손으로 설명했다.

[모의 질문](rehearsal.md#b5-2-e13) · [재현](reproduction.md#b5-2-e13) · [답변](answers.md#b5-2-e13) · [설명](explanations.md#b5-2-e13) · [실제 근거](evidence.md#b5-2-e13)

## B5-2-E14

- [ ] 두 방향의 형제 브랜치 경로 또는 해당 시험을 재현하고 BFS의 거리 층을 표시했다.
- [ ] 양방향 연결이 필요한 이유와 거리 감소 조건이 최단 경로를 보장하는 원리를 설명했다.

[모의 질문](rehearsal.md#b5-2-e14) · [재현](reproduction.md#b5-2-e14) · [답변](answers.md#b5-2-e14) · [설명](explanations.md#b5-2-e14) · [실제 근거](evidence.md#b5-2-e14)

## B5-2-E15

- [ ] 동률이 있는 테스트 입력에서 상대 순서 유지와 표준 정렬 호출 금지 검사를 확인했다.
- [ ] 분할 깊이와 층별 병합 비용으로 평균·최악 복잡도 및 안정성 조건을 설명했다.

[모의 질문](rehearsal.md#b5-2-e15) · [재현](reproduction.md#b5-2-e15) · [답변](answers.md#b5-2-e15) · [설명](explanations.md#b5-2-e15) · [실제 근거](evidence.md#b5-2-e15)

## B5-2-E16

- [ ] 단일 토큰 역색인과 전체 순회가 같은 후보를 반환한 기록과 인덱스 코드를 대조했다.
- [ ] 색인 조회의 후보 수 비용과 후보가 많거나 메시지가 길 때의 한계를 설명했다.

[모의 질문](rehearsal.md#b5-2-e16) · [재현](reproduction.md#b5-2-e16) · [답변](answers.md#b5-2-e16) · [설명](explanations.md#b5-2-e16) · [실제 근거](evidence.md#b5-2-e16)

## B5-2-E17

- [ ] 100개와 1,000개 선형 이력의 실측 표에서 LOG·PATH·날짜 정렬의 시간을 대조했다.
- [ ] 측정 조건을 밝히고, 관측된 비용과 자식 인덱스 유지 등 제안하는 개선책을 구분해 설명했다.

[모의 질문](rehearsal.md#b5-2-e17) · [재현](reproduction.md#b5-2-e17) · [답변](answers.md#b5-2-e17) · [설명](explanations.md#b5-2-e17) · [실제 근거](evidence.md#b5-2-e17)

## B5-2-E18

- [ ] 현재 PATH와 ANCESTORS 결과를 재현하고, 같은 그래프에서 부모 방향만 따라갈 수 있는 노드를 표시했다.
- [ ] 부모 방향 전용 PATH에서 형제 경로가 사라지는 이유와 현재 역방향 BFS를 바꿀 위치를 설명했다.

[모의 질문](rehearsal.md#b5-2-e18) · [재현](reproduction.md#b5-2-e18) · [답변](answers.md#b5-2-e18) · [설명](explanations.md#b5-2-e18) · [실제 근거](evidence.md#b5-2-e18)

## B5-2-E19

- [ ] 현재 기본·작성자 옵션의 순서가 다른 시험에서 부모와 자식의 작성자를 대조했다.
- [ ] 진입 차수 0인 후보에만 작성자 우선순위를 적용하는 가정의 알고리즘을 설명했다.

[모의 질문](rehearsal.md#b5-2-e19) · [재현](reproduction.md#b5-2-e19) · [답변](answers.md#b5-2-e19) · [설명](explanations.md#b5-2-e19) · [실제 근거](evidence.md#b5-2-e19)

## B5-2-E20

- [ ] 현재 카운터의 반복 실행과 충돌 주입 시험에서 생성 ID를 확인했다.
- [ ] 난수 ID를 가정한 결정적 후보 주입, 충돌 재시도, CLI 출력의 ID 수집 전략을 설명했다.

[모의 질문](rehearsal.md#b5-2-e20) · [재현](reproduction.md#b5-2-e20) · [답변](answers.md#b5-2-e20) · [설명](explanations.md#b5-2-e20) · [실제 근거](evidence.md#b5-2-e20)
