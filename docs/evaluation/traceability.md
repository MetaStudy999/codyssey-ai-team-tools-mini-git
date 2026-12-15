# B5-2 요구사항·평가·검증 추적표

[공식 요구사항](../mission.md) · [공식 평가 원문](criteria.md). 내부 ID이며 공식 배점이 아니다. 원문 절별 요구사항 묶음이며 세부 조건은 원문 우선. 코드와 시험 결과는 구현 커밋 및 로컬 검증 기록으로 연결한다. [최초 실행 기록](../progress.md#단계-07-실제-시험) · [최소 지원 버전 실행 기록](../progress.md#단계-07-후속-실제-시험)

[구조 개선 이후 검증 기록](../evidence/kp-verification.md) · [후속 품질 검증](../evidence/quality-followup.md) · [시험 분류](../../tests/README.md)

## 필수 요구사항 및 로컬 시험

| REQ-ID | 원문 절 | 요구사항 | TEST-ID / 검증 범위 | 코드·증거 | 상태 |
|---|---|---|---|---|---|
| B5-2-R01 | 2.4~2.5, 4.1 | CLI/REPL·대소문자·따옴표·오류·엔트리포인트와 README | B5-2-T01: 실행·파싱·오류·종료 검증 | [CLI](../../src/mini_git/cli.py) · `ProcessTests`, `CommandTests` | PASS |
| B5-2-R02 | 4.2 | 커밋 노드 필드·부모·DAG·빠른 조회·세션 내 유일 hash | B5-2-T02: 노드/간선·사이클 방지·고유성 확인 | [저장소](../../src/mini_git/repository.py) · `RepositoryTests` 및 사이클 시험 | PASS |
| B5-2-R03 | 4.3 | 키워드 split/lower 및 author 역색인 2종 | B5-2-T03: 후보 조회·인덱스 갱신·검색 정확성 | [역색인](../../src/mini_git/search_index.py) · 토큰·작성자·검색구 시험 | PASS |
| B5-2-R04 | 4.4 | 표준 정렬 API 금지·비교 기준 변경 | B5-2-T04: 직접 정렬·다중 기준·경계·소스 검토 | [병합 정렬](../../src/mini_git/sorting.py) · 안정성 시험 및 `SourceTests` | PASS |
| B5-2-R05 | 4.5.1~4.5.4 | INIT·BRANCH·SWITCH·COMMIT·HEAD/인덱스 갱신 | B5-2-T05: 초기화·분기·전환·부모·커밋 확인 | [저장소](../../src/mini_git/repository.py) · 초기화·분기·재초기화 시험 | PASS |
| B5-2-R06 | 4.5.5 | LOG 부모가 항상 먼저·4개 필드 식별 | B5-2-T06: 분기/병합 그래프 출력 선후 검증 | [위상 정렬](../../src/mini_git/graph.py) · 다중 부모 위치 검증 및 실제 CLI | PASS |
| B5-2-R07 | 4.5.6 | LOG --sort-by=date/author·동률 자유 | B5-2-T07: 날짜/작성자·동률 및 정렬 결과 검증 | [LOG 옵션](../../src/mini_git/cli.py) · 날짜·작성자 순서 및 동률 시험 | PASS |
| B5-2-R08 | 4.5.7 | PATH 무방향 최단 경로·No path·사전순 동률 | B5-2-T08: 연결/단절/동률/동일 노드 경로 검증 | [BFS](../../src/mini_git/graph.py) · 다중 경로·단절·동일 노드 및 25,600쌍 대조 | PASS |
| B5-2-R09 | 4.5.8 | ANCESTORS 모든 조상 | B5-2-T09: 분기·다중 부모·중복·누락 확인 | [조상 탐색](../../src/mini_git/graph.py) · 다중 부모·중복·루트 시험 | PASS |
| B5-2-R10 | 4.5.9~4.5.10 | SEARCH keyword/author 역색인 | B5-2-T10: 토큰·대소문자·작성자·없는 결과 | [역색인](../../src/mini_git/search_index.py) · 키워드·작성자·결과 없음 및 실제 CLI | PASS |
| B5-2-R11 | 6~7 | Python 3.10+·금지 라이브러리/API·독립 함수/클래스·주석·범위 | B5-2-T11: 환경 및 소스 정적 검토·문서·필수 결과물 확인 | [소스 제약 시험](../../tests/unit/source_cases.py) · `SourceTests`와 수동 소스 검토 · [3.10.22·3.12.3 실행](../progress.md#단계-07-후속-실제-시험) · [README](../../README.md) | PASS |

## 평가 문항별 추적 (원문 순서)

| EVAL-ID | 공식 평가 문항 | 관련 REQ / TEST | 답변·설명·재현·증거 | 학습 장 / 준비 상태 | 시험 상태 |
|---|---|---|---|---|---|
| B5-2-E01 | `INIT <user_name>` 실행 후 `main` 브랜치/HEAD/현재 사용자 설정이 정상적으로 초기화되어 있는가? | B5-2-R05 / B5-2-T05 | [answers](answers.md#b5-2-e01) · [설명](explanations.md#b5-2-e01) · [evidence](evidence.md#b5-2-e01) · [reproduction](reproduction.md#b5-2-e01) | 3·4·10장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E02 | `BRANCH <name>` 생성 후 `SWITCH <name>`로 전환되며, 이후 `COMMIT`이 해당 브랜치에 반영되는가? | B5-2-R05 / B5-2-T05 | [answers](answers.md#b5-2-e02) · [설명](explanations.md#b5-2-e02) · [evidence](evidence.md#b5-2-e02) · [reproduction](reproduction.md#b5-2-e02) | 3·4장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E03 | `LOG`가 “부모 커밋이 자식 커밋보다 먼저” 출력되도록 동작하는가? | B5-2-R06 / B5-2-T06 | [answers](answers.md#b5-2-e03) · [설명](explanations.md#b5-2-e03) · [evidence](evidence.md#b5-2-e03) · [reproduction](reproduction.md#b5-2-e03) | 5·11장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E04 | `PATH <a> <b>`가 경로가 있으면 최단 경로를, 없으면 `No path`를 출력하는가? | B5-2-R08 / B5-2-T08 | [answers](answers.md#b5-2-e04) · [설명](explanations.md#b5-2-e04) · [evidence](evidence.md#b5-2-e04) · [reproduction](reproduction.md#b5-2-e04) | 6·11장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E05 | `ANCESTORS <hash>`가 모든 조상을 빠짐없이 출력하는가? | B5-2-R09 / B5-2-T09 | [answers](answers.md#b5-2-e05) · [설명](explanations.md#b5-2-e05) · [evidence](evidence.md#b5-2-e05) · [reproduction](reproduction.md#b5-2-e05) | 7·11장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E06 | `SEARCH <keyword>` / `SEARCH --author=<name>` / `LOG --sort-by=date\|author`가 요구사항대로 동작하는가? | B5-2-R03 / B5-2-T03; B5-2-R07 / B5-2-T07; B5-2-R10 / B5-2-T10 | [answers](answers.md#b5-2-e06) · [설명](explanations.md#b5-2-e06) · [evidence](evidence.md#b5-2-e06) · [reproduction](reproduction.md#b5-2-e06) | 8·9·10·11장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E07 | 커밋 저장소/브랜치/HEAD/사용자 정보를 어떤 구조로 분리했고, 각 책임을 설명할 수 있는가? | B5-2-R02 / B5-2-T02; B5-2-R05 / B5-2-T05 | [answers](answers.md#b5-2-e07) · [설명](explanations.md#b5-2-e07) · [evidence](evidence.md#b5-2-e07) · [reproduction](reproduction.md#b5-2-e07) | 2·3·4장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E08 | 커밋 hash로 빠르게 조회하기 위해 어떤 키-값 구조를 사용했고, 중복/충돌을 어떻게 방지했는지 설명할 수 있는가? | B5-2-R02 / B5-2-T02 | [answers](answers.md#b5-2-e08) · [설명](explanations.md#b5-2-e08) · [evidence](evidence.md#b5-2-e08) · [reproduction](reproduction.md#b5-2-e08) | 3장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E09 | 커밋이 추가될 때 역색인(author/keyword)을 어떤 시점에, 어떤 방식으로 갱신하도록 설계했는지 설명할 수 있는가? | B5-2-R03 / B5-2-T03; B5-2-R05 / B5-2-T05 | [answers](answers.md#b5-2-e09) · [설명](explanations.md#b5-2-e09) · [evidence](evidence.md#b5-2-e09) · [reproduction](reproduction.md#b5-2-e09) | 4·8장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E10 | `LOG`, `PATH`, `ANCESTORS`에서 사용하는 그래프 탐색 로직을 어떻게 재사용 가능하게 구성했는지 설명할 수 있는가? | B5-2-R06 / B5-2-T06; B5-2-R08 / B5-2-T08; B5-2-R09 / B5-2-T09 | [answers](answers.md#b5-2-e10) · [설명](explanations.md#b5-2-e10) · [evidence](evidence.md#b5-2-e10) · [reproduction](reproduction.md#b5-2-e10) | 5·6·7장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E11 | 주요 함수/클래스에 docstring/주석을 어떤 기준으로 작성했는지 설명할 수 있는가? | B5-2-R11 / B5-2-T11 | [answers](answers.md#b5-2-e11) · [설명](explanations.md#b5-2-e11) · [evidence](evidence.md#b5-2-e11) · [reproduction](reproduction.md#b5-2-e11) | 2·3·13장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E12 | 커밋 그래프가 왜 DAG여야 하는지, 사이클이 생기면 어떤 문제가 발생하는지 설명할 수 있는가? | B5-2-R02 / B5-2-T02 | [answers](answers.md#b5-2-e12) · [설명](explanations.md#b5-2-e12) · [evidence](evidence.md#b5-2-e12) · [reproduction](reproduction.md#b5-2-e12) | 3·5장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E13 | `LOG`에서 “부모가 먼저” 조건을 만족시키기 위해 어떤 접근(예: 위상 정렬 성격의 출력)을 적용했는지 설명할 수 있는가? | B5-2-R06 / B5-2-T06 | [answers](answers.md#b5-2-e13) · [설명](explanations.md#b5-2-e13) · [evidence](evidence.md#b5-2-e13) · [reproduction](reproduction.md#b5-2-e13) | 5장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E14 | `PATH`에서 최단 경로를 찾기 위해 어떤 알고리즘(예: BFS)을 선택했고, 간선을 무방향으로 정의한 이유를 설명할 수 있는가? | B5-2-R08 / B5-2-T08 | [answers](answers.md#b5-2-e14) · [설명](explanations.md#b5-2-e14) · [evidence](evidence.md#b5-2-e14) · [reproduction](reproduction.md#b5-2-e14) | 6장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E15 | 정렬 알고리즘의 평균/최악 시간복잡도와 안정 정렬 여부를 설명할 수 있는가? | B5-2-R04 / B5-2-T04; B5-2-R07 / B5-2-T07 | [answers](answers.md#b5-2-e15) · [설명](explanations.md#b5-2-e15) · [evidence](evidence.md#b5-2-e15) · [reproduction](reproduction.md#b5-2-e15) | 9·11장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E16 | 역색인이 순회 검색보다 빠른 이유를, 자료구조/시간복잡도 관점에서 설명할 수 있는가? | B5-2-R03 / B5-2-T03; B5-2-R10 / B5-2-T10 | [answers](answers.md#b5-2-e16) · [설명](explanations.md#b5-2-e16) · [evidence](evidence.md#b5-2-e16) · [reproduction](reproduction.md#b5-2-e16) | 8·11장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E17 | 커밋 수가 10배 늘어났을 때 병목이 될 지점을 예측하고, 개선 방향(자료구조/알고리즘)을 설명할 수 있는가? | B5-2-R02 / B5-2-T02; B5-2-R03 / B5-2-T03; B5-2-R04 / B5-2-T04; B5-2-R08 / B5-2-T08 | [answers](answers.md#b5-2-e17) · [설명](explanations.md#b5-2-e17) · [evidence](evidence.md#b5-2-e17) · [reproduction](reproduction.md#b5-2-e17) | 3·6·8·9·11장 / VERIFIED | PASS (로컬 근거) |
| B5-2-E18 | `PATH`의 간선 정의를 “부모 방향만 허용”으로 바꾸면 결과가 어떻게 달라지고, 구현은 무엇을 바꿔야 하는지 설명할 수 있는가? | B5-2-R08 / B5-2-T08 | [answers](answers.md#b5-2-e18) · [설명](explanations.md#b5-2-e18) · [evidence](evidence.md#b5-2-e18) · [reproduction](reproduction.md#b5-2-e18) | 6·7장 / VERIFIED | PASS (현재 기능), 확장 답변은 REFERENCE |
| B5-2-E19 | `LOG --sort-by=author` 요구사항이 “부모-자식 선후도 유지”로 강화된다면, 어떤 전략으로 해결할지 설명할 수 있는가? | B5-2-R04 / B5-2-T04; B5-2-R06 / B5-2-T06; B5-2-R07 / B5-2-T07 | [answers](answers.md#b5-2-e19) · [설명](explanations.md#b5-2-e19) · [evidence](evidence.md#b5-2-e19) · [reproduction](reproduction.md#b5-2-e19) | 5·9장 / VERIFIED | PASS (현재 기능), 확장 답변은 REFERENCE |
| B5-2-E20 | 해시 생성 방식을 카운터 기반 ↔ 난수 기반으로 바꿀 때 테스트/재현성/디버깅에 미치는 영향을 설명할 수 있는가? | B5-2-R02 / B5-2-T02 | [answers](answers.md#b5-2-e20) · [설명](explanations.md#b5-2-e20) · [evidence](evidence.md#b5-2-e20) · [reproduction](reproduction.md#b5-2-e20) | 3·11장 / VERIFIED | PASS (현재 기능), 확장 답변은 REFERENCE |

Python 3.10.22와 3.12.3의 인터프리터로 동일 코드의 전체 자동 시험 및 터미널 흐름을 실행했다. [20개 ID의 후속 평가 근거](../progress.md#단계-08-후속-평가-근거)

## 선택 과제와 검증 기록

§5 Diff·Merge·정렬 성능 비교는 선택. 부모 방향만 허용하는 PATH 및 부모 선후를 유지하는 옵션 정렬은 공식 평가의 확장 질문이며 필수 구현 범위를 변경하지 않는다. 선택 기능의 회귀 시험은 기존 실습 코드에서 수행했다. 학습자 직접 재현·리허설·공식 채점은 NOT_VERIFIED다. [시험 기록](../progress.md#단계-07-실제-시험) · [20개 ID 근거](../progress.md#단계-08-평가-id별-근거)
