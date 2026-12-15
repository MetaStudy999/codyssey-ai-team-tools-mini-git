# B5-2 평가 근거

로컬 환경과 검증 커밋, 재현 명령, 실제 출력은 진행 기록에 있다. Python 3.10.22 및 3.12.3에서 동일 구현의 자동 시험과 터미널 흐름을 실행했다. [최초 실행 기록](../progress.md#단계-07-실제-시험) · [후속 버전별 실행](../progress.md#단계-07-후속-실제-시험) · [ID별 근거](../progress.md#단계-08-후속-평가-근거)

[공식 평가](criteria.md) · [추적표](traceability.md) · [평가 현장 안내](EVALUATION_GUIDE.md). 로컬 코드·시험 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

[최신 구조 개선 검증](../evidence/kp-verification.md)

## B5-2-E01

**공식 질의:** `INIT <user_name>` 실행 후 `main` 브랜치/HEAD/현재 사용자 설정이 정상적으로 초기화되어 있는가?

main, HEAD, 작성자와 첫 커밋의 빈 부모 튜플. 로컬 PASS.

코드 [repository.py](../../src/mini_git/repository.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E02

**공식 질의:** `BRANCH <name>` 생성 후 `SWITCH <name>`로 전환되며, 이후 `COMMIT`이 해당 브랜치에 반영되는가?

공통 부모와 main/feature의 독립적인 브랜치 끝. 로컬 PASS.

코드 [repository.py](../../src/mini_git/repository.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E03

**공식 질의:** `LOG`가 “부모 커밋이 자식 커밋보다 먼저” 출력되도록 동작하는가?

순서를 뒤집은 다중 부모 그래프의 모든 간선 선후. 로컬 PASS.

코드 [graph.py](../../src/mini_git/graph.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E04

**공식 질의:** `PATH <a> <b>`가 경로가 있으면 최단 경로를, 없으면 `No path`를 출력하는가?

25,600쌍의 최소 경로와 사전순, CLI의 No path 및 동일 노드. 로컬 PASS.

코드 [graph.py](../../src/mini_git/graph.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E05

**공식 질의:** `ANCESTORS <hash>`가 모든 조상을 빠짐없이 출력하는가?

다중 부모의 모든 조상과 공통 조상 중복 제거. 로컬 PASS.

코드 [graph.py](../../src/mini_git/graph.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E06

**공식 질의:** `SEARCH <keyword>` / `SEARCH --author=<name>` / `LOG --sort-by=date|author`가 요구사항대로 동작하는가?

키워드·작성자·연속 토큰과 실제 날짜/작성자 순서. 로컬 PASS.

코드 [search_index.py](../../src/mini_git/search_index.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E07

**공식 질의:** 커밋 저장소/브랜치/HEAD/사용자 정보를 어떤 구조로 분리했고, 각 책임을 설명할 수 있는가?

커밋 맵, 브랜치 맵, HEAD, 작성자에서 읽은 초기화·분기 상태. 로컬 PASS.

코드 [repository.py](../../src/mini_git/repository.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E08

**공식 질의:** 커밋 hash로 빠르게 조회하기 위해 어떤 키-값 구조를 사용했고, 중복/충돌을 어떻게 방지했는지 설명할 수 있는가?

충돌 후보 건너뛰기, 조회 및 초기화 후 ID 유지. 로컬 PASS.

코드 [repository.py](../../src/mini_git/repository.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E09

**공식 질의:** 커밋이 추가될 때 역색인(author/keyword)을 어떤 시점에, 어떤 방식으로 갱신하도록 설계했는지 설명할 수 있는가?

중복 토큰 안의 고유한 후보 및 잘못된 부모 등록 뒤 인덱스 보존. 로컬 PASS.

코드 [search_index.py](../../src/mini_git/search_index.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E10

**공식 질의:** `LOG`, `PATH`, `ANCESTORS`에서 사용하는 그래프 탐색 로직을 어떻게 재사용 가능하게 구성했는지 설명할 수 있는가?

같은 커밋 맵을 사용하는 로그·경로·조상 명령 실제 출력. 로컬 PASS.

코드 [graph.py](../../src/mini_git/graph.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E11

**공식 질의:** 주요 함수/클래스에 docstring/주석을 어떤 기준으로 작성했는지 설명할 수 있는가?

문서 문자열과 실행 안내를 수동 검토했다. Python 3.10.22·3.12.3에서 저장소 진입점과 금지 API 소스 검사 PASS.

코드 [main.py](../../src/mini_git/cli.py) · [시험 지도](../../tests/README.md) · [버전별 실행 근거](../progress.md#단계-07-후속-실제-시험)

## B5-2-E12

**공식 질의:** 커밋 그래프가 왜 DAG여야 하는지, 사이클이 생기면 어떤 문제가 발생하는지 설명할 수 있는가?

기존 부모 조건과 별도 주입한 순환 그래프 오류. 로컬 PASS.

코드 [repository.py](../../src/mini_git/repository.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E13

**공식 질의:** `LOG`에서 “부모가 먼저” 조건을 만족시키기 위해 어떤 접근(예: 위상 정렬 성격의 출력)을 적용했는지 설명할 수 있는가?

진입 차수 방식이 모든 부모의 출력 선후를 보장. 로컬 PASS.

코드 [graph.py](../../src/mini_git/graph.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E14

**공식 질의:** `PATH`에서 최단 경로를 찾기 위해 어떤 알고리즘(예: BFS)을 선택했고, 간선을 무방향으로 정의한 이유를 설명할 수 있는가?

부모·자식 방향의 최단 경로 및 형제 브랜치 사이의 실제 PATH. 로컬 PASS.

코드 [graph.py](../../src/mini_git/graph.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E15

**공식 질의:** 정렬 알고리즘의 평균/최악 시간복잡도와 안정 정렬 여부를 설명할 수 있는가?

동률에서 입력 상대 순서 유지와 금지 API 검사. 로컬 PASS.

코드 [sorting.py](../../src/mini_git/sorting.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E16

**공식 질의:** 역색인이 순회 검색보다 빠른 이유를, 자료구조/시간복잡도 관점에서 설명할 수 있는가?

역색인 단위 검증 및 100/1,000개 데이터에서 순회 조회와 동일 후보 확인. 로컬 PASS.

코드 [search_index.py](../../src/mini_git/search_index.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E17

**공식 질의:** 커밋 수가 10배 늘어났을 때 병목이 될 지점을 예측하고, 개선 방향(자료구조/알고리즘)을 설명할 수 있는가?

100개와 1,000개의 기본 LOG·PATH·날짜 정렬 실행 시간. 그래프 및 정렬의 비용 분석. 로컬 PASS.

코드 [graph.py](../../src/mini_git/graph.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E18

**공식 질의:** `PATH`의 간선 정의를 “부모 방향만 허용”으로 바꾸면 결과가 어떻게 달라지고, 구현은 무엇을 바꿔야 하는지 설명할 수 있는가?

형제 커밋 PATH와 부모만 따라가는 ANCESTORS 출력으로 방향 변경 설명. 현재 기능 PASS. 변경 조건의 설명은 REFERENCE.

코드 [graph.py](../../src/mini_git/graph.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E19

**공식 질의:** `LOG --sort-by=author` 요구사항이 “부모-자식 선후도 유지”로 강화된다면, 어떤 전략으로 해결할지 설명할 수 있는가?

Zara 부모와 Alice 자식의 순서 충돌 예제로 우선순위 위상 정렬 설명. 현재 기능 PASS. 변경 조건의 설명은 REFERENCE.

코드 [graph.py](../../src/mini_git/graph.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

## B5-2-E20

**공식 질의:** 해시 생성 방식을 카운터 기반 ↔ 난수 기반으로 바꿀 때 테스트/재현성/디버깅에 미치는 영향을 설명할 수 있는가?

기존 카운터 재현성과 충돌 검사를 근거로 난수 생성 시 시험 전략 설명. 현재 기능 PASS. 변경 조건의 설명은 REFERENCE.

코드 [repository.py](../../src/mini_git/repository.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)
