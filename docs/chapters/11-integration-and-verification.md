# B5-2 제11장. 통합 실습 및 검증

> 교안 V1.0 · 공식 원문 4.2~4.5, 7.1~7.3. 기존 CLI 통합 재검증 8/8 PASS 및 2개 입력 크기 실측. 사용자 인수 및 최소 버전 NOT_VERIFIED.

[제10장](10-cli-repl-and-errors.md) · [미션 원문](../mission.md) · [실습](../labs/11-integration-and-verification.md)

## 학습 목표

- 한 저장소 세션에서 필수 명령 및 옵션을 재현한다.
- 동률 경로, 해시 충돌, 실패 후 상태, 안정 정렬을 검증한다.
- 소스 제한과 데이터 증가에 따른 병목을 실제 측정 근거로 설명한다.

## 11.1 INIT부터 분기 커밋·LOG·탐색·검색·정렬 시나리오

제10장 MiniGit의 동일 세션에서 INIT Alice → COMMIT root → BRANCH f → SWITCH f → COMMIT login → SWITCH main → COMMIT payment 순으로 실행한다. 실제 Git 파일을 만들지 않는다. 해시는 세션 내 카운터 식별자다.

```mermaid
flowchart BT
 B[c000002 login] --> A[c000001 root]
 C[c000003 payment] --> A
```

| 명령 | 검증 기준 |
|---|---|
| LOG | 루트가 두 자식보다 먼저 |
| PATH c000002 c000003 | c000002->c000001->c000003 |
| ANCESTORS c000003 | c000001 |
| SEARCH LOGIN / SEARCH --author=Alice | 각각 1건 / 3건 |
| LOG --sort-by=date / author | 해당 비교 기준, 기본 LOG와 구분 |

출력 형식과 실제 시간은 구현에 따라 달라질 수 있다. 옵션 정렬의 정확한 기준과 동률은 제9장 시험에 연결한다.

## 11.2 최단 경로 동률·중복 해시·오류·경계 사례

너비 우선 탐색(BFS)은 무가중치 그래프의 최단 간선 수를 찾는다. 동률은 전체 경로 문자열의 사전순을 비교한다. 가상 그래프 S→a→T와 S→a-→T에서는 S->a-->T가 문자열 비교상 먼저다. 같은 노드와 단절 경로도 확인한다. 카운터를 의도적으로 되돌리는 독립 시험에서 중복 ID 후보를 건너뛰는지 검증한다. 이는 실제 저장소 변경이 아니다. 잘못된 명령은 저장소의 키 수와 HEAD를 보존해야 한다. 정확한 오류 문자열은 제10장 테스트에 연결한다.

카운터 기반 ID는 같은 순서 입력의 재현에 편리하고 난수 기반은 충돌 검사 및 시험 고정 시드/주입 생성기가 필요할 수 있다. 실제 난수 ID로 변경하지 않는다.

## 11.3 소스의 금지 API·모듈·주석 검토

원문은 sorted(), list.sort() 등 표준 정렬 API와 그래프 전용 라이브러리를 금지한다. list/dict/set은 허용한다. AST(추상 구문 트리)로 직접 sorted/.sort 호출 및 networkx/igraph import를 검사한다. 검사는 대표적인 금지 API를 확인하며 별칭이나 다른 라이브러리까지 전수 탐지하지 못한다. 수동으로 각 모듈 및 주석/docstring을 확인하고 실제 소스 구조와 대응시킨다. 기본 LOG, PATH, ANCESTORS, SEARCH, 정렬의 독립 책임을 유지한다.

## 11.4 커밋 10배 증가 시 병목·재현성·개선 분석

실제 Python 3.13.5에서 선형 커밋 이력 100개와 1000개를 만들고 각 명령을 3회 실행한 중앙값을 측정했다.

| 커밋 수 | SEARCH(ms) | LOG(ms) | PATH(ms) |
|---:|---:|---:|---:|
| 100 | 0.016 | 0.174 | 0.120 |
| 1000 | 0.013 | 1.809 | 5.271 |

SEARCH는 1건만 일치하도록 고정했으며 인덱스 후보 수가 많아지면 출력 비용도 증가한다. LOG는 모든 노드를 출력한다. PATH는 부모 맵·인접 목록 구축과 BFS 외 전체 문자열 저장/비교 비용을 가진다. 긴 선형 경로에서 중간 문자열 누적 비용이 커질 수 있다. 위 시간은 출력 문자열 생성까지 포함하며 화면 출력은 제외한다. 실제 다른 환경, 분기 수, 키 길이 및 부하에 따라 달라진다. 개선 후보는 인접 목록 재사용, 경로 표현 비용 감소 및 출력 페이지 분할이다. 원문 동률 규칙은 유지해야 한다. 이는 병목 가설이며 프로파일링을 통한 원인 확정은 아직 미검증이다.

## 평가 연결

[B5-2-E03](../evaluation/EVALUATION_GUIDE.md#b5-2-e03) · [B5-2-E04](../evaluation/EVALUATION_GUIDE.md#b5-2-e04) · [B5-2-E05](../evaluation/EVALUATION_GUIDE.md#b5-2-e05) · [B5-2-E06](../evaluation/EVALUATION_GUIDE.md#b5-2-e06) · [B5-2-E15](../evaluation/EVALUATION_GUIDE.md#b5-2-e15) · [B5-2-E16](../evaluation/EVALUATION_GUIDE.md#b5-2-e16) · [B5-2-E17](../evaluation/EVALUATION_GUIDE.md#b5-2-e17) · [B5-2-E20](../evaluation/EVALUATION_GUIDE.md#b5-2-e20). [추적표](../evaluation/traceability.md) 원문 유지.

## 이해 확인

1. 기본 LOG와 옵션 정렬은 동일한가? — 부모 선후와 기준 정렬을 구분한다.
2. 동률 PATH는 무엇을 비교하나? — 전체 경로 문자열이다.
3. 검색 시간이 감소했다는 것이 성능 향상인가? — 작은 측정 차이로 단정할 수 없다.
4. 난수 해시 사용 시 재현성은? — 충돌 검사와 ID 생성기 제어가 필요하다.

## 다음 장

제12장. 선택 과제: 비교·병합·정렬 성능.
