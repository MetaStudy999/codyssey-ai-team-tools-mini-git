# B5-2 평가 재현

저장소 루트에서 Python 3.10 이상으로 실행한다. 현재 코드로 전체 재현은 `python3 -B -m unittest -v`를 사용한다. [실제 CLI 입력과 출력](../progress.md#단계-07-실제-시험)

[공식 평가](criteria.md) · [추적표](traceability.md) · [평가 현장 안내](EVALUATION_GUIDE.md). 로컬 코드·시험 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

## B5-2-E01

**공식 질의:** `INIT <user_name>` 실행 후 `main` 브랜치/HEAD/현재 사용자 설정이 정상적으로 초기화되어 있는가?

`python3 -B -m unittest -v test_mini_git.RepositoryTests.test_initial_state`

기대·관측 결과는 main, HEAD, 작성자와 첫 커밋의 빈 부모 튜플이다. 로컬 PASS.

## B5-2-E02

**공식 질의:** `BRANCH <name>` 생성 후 `SWITCH <name>`로 전환되며, 이후 `COMMIT`이 해당 브랜치에 반영되는가?

`python3 -B -m unittest -v test_mini_git.RepositoryTests.test_branch_updates_only_its_tip`

기대·관측 결과는 공통 부모와 main/feature의 독립적인 브랜치 끝이다. 로컬 PASS.

## B5-2-E03

**공식 질의:** `LOG`가 “부모 커밋이 자식 커밋보다 먼저” 출력되도록 동작하는가?

`python3 -B -m unittest -v test_mini_git.GraphAndSortingTests.test_parent_first_checks_every_edge_in_shuffled_graph`

기대·관측 결과는 순서를 뒤집은 다중 부모 그래프의 모든 간선 선후이다. 로컬 PASS.

## B5-2-E04

**공식 질의:** `PATH <a> <b>`가 경로가 있으면 최단 경로를, 없으면 `No path`를 출력하는가?

`python3 -B -m unittest -v test_mini_git.GraphAndSortingTests.test_path_matches_exhaustive_small_graphs test_mini_git.CommandTests.test_cli_no_path_between_independent_branch_roots`

기대·관측 결과는 25,600쌍의 최소 경로와 사전순, CLI의 No path 및 동일 노드이다. 로컬 PASS.

## B5-2-E05

**공식 질의:** `ANCESTORS <hash>`가 모든 조상을 빠짐없이 출력하는가?

`python3 -B -m unittest -v test_mini_git.GraphAndSortingTests.test_all_ancestors_without_duplicates_or_child_edges`

기대·관측 결과는 다중 부모의 모든 조상과 공통 조상 중복 제거이다. 로컬 PASS.

## B5-2-E06

**공식 질의:** `SEARCH <keyword>` / `SEARCH --author=<name>` / `LOG --sort-by=date|author`가 요구사항대로 동작하는가?

`python3 -B -m unittest -v test_mini_git.RepositoryTests.test_index_normalizes_tokens_and_preserves_exact_author test_mini_git.RepositoryTests.test_quoted_phrase_checks_order_and_word_boundaries test_mini_git.GraphAndSortingTests.test_log_date_and_author_orders_are_independent_of_parent_order`

기대·관측 결과는 키워드·작성자·연속 토큰과 실제 날짜/작성자 순서이다. 로컬 PASS.

## B5-2-E07

**공식 질의:** 커밋 저장소/브랜치/HEAD/사용자 정보를 어떤 구조로 분리했고, 각 책임을 설명할 수 있는가?

`python3 -B -m unittest -v test_mini_git.RepositoryTests.test_initial_state test_mini_git.RepositoryTests.test_branch_updates_only_its_tip`

기대·관측 결과는 커밋 맵, 브랜치 맵, HEAD, 작성자에서 읽은 초기화·분기 상태이다. 로컬 PASS.

## B5-2-E08

**공식 질의:** 커밋 hash로 빠르게 조회하기 위해 어떤 키-값 구조를 사용했고, 중복/충돌을 어떻게 방지했는지 설명할 수 있는가?

`python3 -B -m unittest -v test_mini_git.RepositoryTests.test_ids_are_reproducible_and_collision_is_skipped test_mini_git.RepositoryTests.test_reinitialization_clears_history_without_reusing_ids`

기대·관측 결과는 충돌 후보 건너뛰기, 조회 및 초기화 후 ID 유지이다. 로컬 PASS.

## B5-2-E09

**공식 질의:** 커밋이 추가될 때 역색인(author/keyword)을 어떤 시점에, 어떤 방식으로 갱신하도록 설계했는지 설명할 수 있는가?

`python3 -B -m unittest -v test_mini_git.RepositoryTests.test_index_normalizes_tokens_and_preserves_exact_author test_mini_git.RepositoryTests.test_invalid_parent_references_preserve_graph_and_indexes`

기대·관측 결과는 중복 토큰 안의 고유한 후보 및 잘못된 부모 등록 뒤 인덱스 보존이다. 로컬 PASS.

## B5-2-E10

**공식 질의:** `LOG`, `PATH`, `ANCESTORS`에서 사용하는 그래프 탐색 로직을 어떻게 재사용 가능하게 구성했는지 설명할 수 있는가?

`python3 -B -m unittest -v test_mini_git.ProcessTests.test_full_flow_through_entry_point`

기대·관측 결과는 같은 커밋 맵을 사용하는 로그·경로·조상 명령 실제 출력이다. 로컬 PASS.

## B5-2-E11

**공식 질의:** 주요 함수/클래스에 docstring/주석을 어떤 기준으로 작성했는지 설명할 수 있는가?

`python3 -B -m unittest -v test_mini_git.SourceTests test_mini_git.ProcessTests`

기대·관측 결과는 문서 문자열과 실행 안내 수동 검토, 소스 제약과 실제 실행 진입점이다. 로컬 PASS.

## B5-2-E12

**공식 질의:** 커밋 그래프가 왜 DAG여야 하는지, 사이클이 생기면 어떤 문제가 발생하는지 설명할 수 있는가?

`python3 -B -m unittest -v test_mini_git.RepositoryTests.test_invalid_parent_references_preserve_graph_and_indexes test_mini_git.GraphAndSortingTests.test_topological_log_detects_a_cycle`

기대·관측 결과는 기존 부모 조건과 별도 주입한 순환 그래프 오류이다. 로컬 PASS.

## B5-2-E13

**공식 질의:** `LOG`에서 “부모가 먼저” 조건을 만족시키기 위해 어떤 접근(예: 위상 정렬 성격의 출력)을 적용했는지 설명할 수 있는가?

`python3 -B -m unittest -v test_mini_git.GraphAndSortingTests.test_parent_first_checks_every_edge_in_shuffled_graph`

기대·관측 결과는 진입 차수 방식이 모든 부모의 출력 선후를 보장이다. 로컬 PASS.

## B5-2-E14

**공식 질의:** `PATH`에서 최단 경로를 찾기 위해 어떤 알고리즘(예: BFS)을 선택했고, 간선을 무방향으로 정의한 이유를 설명할 수 있는가?

`python3 -B -m unittest -v test_mini_git.GraphAndSortingTests.test_path_chooses_shortest_and_breaks_ties_in_both_directions test_mini_git.ProcessTests.test_full_flow_through_entry_point`

기대·관측 결과는 부모·자식 방향의 최단 경로 및 형제 브랜치 사이의 실제 PATH이다. 로컬 PASS.

## B5-2-E15

**공식 질의:** 정렬 알고리즘의 평균/최악 시간복잡도와 안정 정렬 여부를 설명할 수 있는가?

`python3 -B -m unittest -v test_mini_git.GraphAndSortingTests.test_stable_sort_keeps_ties_and_leaves_input_unchanged test_mini_git.SourceTests`

기대·관측 결과는 동률에서 입력 상대 순서 유지와 금지 API 검사이다. 로컬 PASS.

## B5-2-E16

**공식 질의:** 역색인이 순회 검색보다 빠른 이유를, 자료구조/시간복잡도 관점에서 설명할 수 있는가?

`python3 -B -m unittest -v test_mini_git.RepositoryTests.test_index_normalizes_tokens_and_preserves_exact_author` · [검색 및 10배 입력 실측](../progress.md#검색-및-10배-입력-실측)

기대·관측 결과는 역색인 단위 검증 및 100/1,000개 데이터에서 순회 조회와 동일 후보 확인이다. 로컬 PASS.

## B5-2-E17

**공식 질의:** 커밋 수가 10배 늘어났을 때 병목이 될 지점을 예측하고, 개선 방향(자료구조/알고리즘)을 설명할 수 있는가?

[검색 및 10배 입력 실측](../progress.md#검색-및-10배-입력-실측)

기대·관측 결과는 100개와 1,000개의 기본 LOG·PATH·날짜 정렬 실행 시간. 그래프 및 정렬의 비용 분석이다. 로컬 PASS.

## B5-2-E18

**공식 질의:** `PATH`의 간선 정의를 “부모 방향만 허용”으로 바꾸면 결과가 어떻게 달라지고, 구현은 무엇을 바꿔야 하는지 설명할 수 있는가?

`python3 -B -m unittest -v test_mini_git.ProcessTests.test_full_flow_through_entry_point test_mini_git.GraphAndSortingTests.test_all_ancestors_without_duplicates_or_child_edges`

기대·관측 결과는 형제 커밋 PATH와 부모만 따라가는 ANCESTORS 출력으로 방향 변경 설명이다. 현재 기능 PASS. 변경 조건의 설명은 REFERENCE.

## B5-2-E19

**공식 질의:** `LOG --sort-by=author` 요구사항이 “부모-자식 선후도 유지”로 강화된다면, 어떤 전략으로 해결할지 설명할 수 있는가?

`python3 -B -m unittest -v test_mini_git.GraphAndSortingTests.test_log_date_and_author_orders_are_independent_of_parent_order`

기대·관측 결과는 Zara 부모와 Alice 자식의 순서 충돌 예제로 우선순위 위상 정렬 설명이다. 현재 기능 PASS. 변경 조건의 설명은 REFERENCE.

## B5-2-E20

**공식 질의:** 해시 생성 방식을 카운터 기반 ↔ 난수 기반으로 바꿀 때 테스트/재현성/디버깅에 미치는 영향을 설명할 수 있는가?

`python3 -B -m unittest -v test_mini_git.RepositoryTests.test_ids_are_reproducible_and_collision_is_skipped test_mini_git.RepositoryTests.test_reinitialization_clears_history_without_reusing_ids`

기대·관측 결과는 기존 카운터 재현성과 충돌 검사를 근거로 난수 생성 시 시험 전략 설명이다. 현재 기능 PASS. 변경 조건의 설명은 REFERENCE.
