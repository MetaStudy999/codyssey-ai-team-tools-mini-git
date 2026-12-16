# B5-2 평가 근거

로컬 환경과 검증 커밋, 재현 명령, 실제 출력은 진행 기록에 있다. Python 3.10.22 및 3.12.3에서 동일 구현의 자동 시험과 터미널 흐름을 실행했다. [최초 실행 기록](../progress.md#단계-07-실제-시험) · [후속 버전별 실행](../progress.md#단계-07-후속-실제-시험) · [ID별 근거](../progress.md#단계-08-후속-평가-근거)

[공식 평가](criteria.md) · [추적표](traceability.md) · [평가 현장 안내](EVALUATION_GUIDE.md). 로컬 코드·시험 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

[최신 구조 개선 검증](../evidence/kp-verification.md)

## 긴급 재평가: 9개 문항 직접 근거 색인 (2026-12-16)

**확인 기준:** main 커밋 [`46a98832c5cb3dfd78099ebfd0566e17e44bf73b`](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/commit/46a98832c5cb3dfd78099ebfd0566e17e44bf73b)의 실제 소스 및 시험 파일을 읽어 대조했다. 아래 줄 단위 링크는 이 커밋에 고정되어 있으므로 추후 다른 코드 변경에도 확인 가능하다.

**실제 자동 시험:** [GitHub Actions 실행 49803721109](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/actions/runs/49803721109), 2026-12-16 22:07 KST, 기준 커밋의 push CI. Python 3.10과 3.12 양쪽 작업의 로그에서 각각 `Ran 36 tests`, `OK`, `TOTAL,279,281,99.3%`을 직접 확인했다. 이는 실행 줄 커버리지이며 문서 이해도나 모든 분기 검증 점수가 아니다. 이번 수정은 문서만 변경하고 실제 제품은 변경하지 않는다.

| 공식 ID | 평가 핵심 | 근거 위치 | 분류 |
|---|---|---|---|
| [E07](#b5-2-e07) | 커밋·브랜치·HEAD·사용자 책임 | [저장소 상태 L20–48](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L20-L48) | 현재 코드·시험 |
| [E08](#b5-2-e08) | 해시맵·중복/충돌 방지 | [ID 생성과 조회 L50–60](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L50-L60) | 현재 코드·시험 |
| [E09](#b5-2-e09) | 역색인 등록 시점 | [커밋 등록 L62–82](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L62-L82), [색인 등록 L7–19](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/search_index.py#L7-L19) | 현재 코드·시험 |
| [E10](#b5-2-e10) | 그래프 탐색 재사용 | [공통 자식 색인 L6–30](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/graph.py#L6-L30), [호출 L83–96](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/cli.py#L83-L96) | 현재 코드·시험 |
| [E11](#b5-2-e11) | 문서 문자열·주석 기준 | [설계 조건 L62–82](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L62-L82), [정렬 설명 L6–25](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/sorting.py#L6-L25) | 현재 소스 수동 검토 |
| [E17](#b5-2-e17) | 10배 증가 병목 | [기존 실제 성능](../evidence/final-preparation.md#분기합류-성능) | 현재 코드·기존 실측·개선안 |
| [E18](#b5-2-e18) | 부모 방향 PATH | [현재 이웃/BFS L33–75](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/graph.py#L33-L75) | 현재 코드·시험 + 변경 설계 |
| [E19](#b5-2-e19) | 작성자 정렬과 부모 선후 | [충돌 시험 L95–109](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/unit/algorithm_cases.py#L95-L109), [현재 LOG L83–87](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/cli.py#L83-L87) | 현재 코드·시험 + 변경 설계 |
| [E20](#b5-2-e20) | 카운터/난수의 재현성 | [현재 ID L50–60](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L50-L60), [ID 시험 L48–68](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/unit/repository_cases.py#L48-L68) | 현재 코드·시험 + 변경 설계 |

**상태:** 9개 문항의 근거 연결 및 설명 자료 보완. E18~E20은 조건 변경 질문이므로 현재 동작의 검증 근거와 미래 설계(REFERENCE)를 분리한다. 학습자의 직접 설명·재현 및 공식 채점은 NOT_VERIFIED이며 평가 AI 통과를 보장하지 않는다.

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

### 직접 확인한 코드 근거 (2026-12-16)

- [Commit L9–17](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L9-L17): 고정 데이터 클래스(frozen dataclass)로 ID·메시지·작성자·시각·부모 ID 튜플을 한 객체에 보관한다.
- [Repository.reset 및 읽기 전용 속성 L20–48](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L20-L48): `_commits: dict[str, Commit]`는 ID → 실제 커밋, `_branches: dict[str, str | None]`는 브랜치 이름 → 끝 커밋 ID, `_head: str`는 현재 브랜치 이름, `author: str`는 현재 사용자이다. `_index`는 검색을 담당하는 별도 객체이다. 모든 상태를 하나의 Repository에서 관리하되 필드별 책임을 분리했다. 커밋/브랜치 사전은 MappingProxyType을 통해 읽기 전용으로 제공한다.
- [branch/switch/commit L84–101](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L84-L101): BRANCH는 끝 ID만 복사, SWITCH는 HEAD 이름만 변경, COMMIT은 현재 브랜치의 끝만 새 ID로 변경한다. HEAD 자체에 커밋 객체가 저장되지 않는다.

공통 분기 실습의 예시 상태(설명용):

```text
_commits  = {c000001: Commit(...), c000002: Commit(...), c000003: Commit(...)}
_branches = {main: c000003, feature: c000002}
_head     = main
author    = Alice
HEAD -> main -> c000003 -> _commits[c000003]
```

**시험 근거:** [초기화·브랜치별 갱신 단위 시험 L10–35](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/unit/repository_cases.py#L10-L35), [읽기 전용 상태 및 정상 전환 시험 L33–64](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/integration/contract_cases.py#L33-L64). 현재 기준 커밋의 원격 통합 시험 36개 중 포함되어 모두 통과했다.

**30초 답변:** 실제 커밋과 브랜치 끝 위치를 서로 다른 사전으로 분리했습니다. HEAD는 선택된 브랜치 이름, author는 작성자입니다. 브랜치를 변경해도 커밋 데이터를 복사하지 않으며 현재 브랜치만 갱신할 수 있습니다.

## B5-2-E08

**공식 질의:** 커밋 hash로 빠르게 조회하기 위해 어떤 키-값 구조를 사용했고, 중복/충돌을 어떻게 방지했는지 설명할 수 있는가?

충돌 후보 건너뛰기, 조회 및 초기화 후 ID 유지. 로컬 PASS.

코드 [repository.py](../../src/mini_git/repository.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

### 직접 확인한 코드 근거 (2026-12-16)

- [reset L27–34](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L27-L34): ID를 키로 갖는 파이썬 사전(dict) 초기화.
- [_next_hash/get L50–60](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L50-L60): 카운터를 증가시켜 `c000001` 형식의 후보를 만들고 기존 키가 아니면 반환한다. 조회는 `self._commits[commit_hash]`로 평균 O(1), 최악 O(n)이다. 이는 ID 길이·해시 비용을 일정하다고 보는 평균/최악 분석이다.
- [add_commit L76–82](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L76-L82): 생성 ID를 실제 사전 키로 사용한다. 재초기화는 이력만 비우고 카운터는 남긴다([초기화 L23–34](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L23-L34)). 따라서 같은 세션의 정상 공개 API 흐름에서 ID를 재사용하지 않는다.
- 여기의 hash는 암호학적 콘텐츠 해시가 아니라 식별자(ID)다. 동일 ID가 생성되는 문제와 서로 다른 키가 사전 내부 해시값에서 충돌하는 문제를 구별해야 한다. 전자는 후보 중복 검사, 후자는 파이썬 사전의 내부 충돌 처리에 맡긴다.

**시험 근거:** [ID 충돌·재초기화 시험 L48–68](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/unit/repository_cases.py#L48-L68): 카운터를 일부러 0으로 되돌려 기존 c000001과 충돌시킨 뒤 c000002가 발급됨을 확인한다. 새 Repository에서는 동일 ID가 시작될 수 있다는 것도 시험하며, 전역 유일성은 주장하지 않는다.

**30초 답변:** 커밋 ID를 키, 커밋 객체를 값으로 하는 해시맵 역할의 사전을 사용합니다. 카운터를 늘려 ID를 만들고 이미 있으면 다시 발급하므로 기존 커밋을 덮어쓰지 않습니다.

## B5-2-E09

**공식 질의:** 커밋이 추가될 때 역색인(author/keyword)을 어떤 시점에, 어떤 방식으로 갱신하도록 설계했는지 설명할 수 있는가?

중복 토큰 안의 고유한 후보 및 잘못된 부모 등록 뒤 인덱스 보존. 로컬 PASS.

코드 [search_index.py](../../src/mini_git/search_index.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

### 직접 확인한 코드 근거 (2026-12-16)

- [Repository.add_commit L62–82](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L62-L82): 부모 중복/존재·시간대 검증 → Commit 생성 → `self._index.add(node)` → 저장소에 등록. [commit L96–101](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L96-L101): 이후 활성 브랜치 끝을 변경한다. 잘못된 부모/시간대는 색인 갱신 전에 거절한다.
- [SearchIndex.add L7–19](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/search_index.py#L7-L19): 작성자 색인 `dict[str, list[str]]`에 정확한 이름으로 ID를 추가한다. 키워드 색인 `dict[str, dict[str, tuple[str, ...]]]`은 소문자로 변환하고 공백으로 분리한 토큰을 set으로 중복 제거한 뒤 단어별로 ID와 원래 토큰 순서를 저장한다.
- [검색 조회 L21–38](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/search_index.py#L21-L38): 단일 단어는 후보 사전에서 직접 조회, 구문은 가장 작은 후보 집합부터 교집합과 토큰 순서를 확인한다. [Repository 검색 L103–109](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L103-L109): 해당 ID만 실제 Commit으로 바꾼다.

예를 들어 Alice의 메시지 `Login login feature`가 c000001이면 작성자 Alice → [c000001], keyword login → {c000001: ('login','login','feature')}, feature → 같은 ID와 토큰 튜플이다. 같은 단어가 두 번 나와도 해당 ID는 한 번만 검색된다.

**시험 근거:** [실패 시 그래프·색인 보호 L37–46](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/unit/repository_cases.py#L37-L46), [단어·작성자·구문 검색 L70–87](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/unit/repository_cases.py#L70-L87), [잘못된 시간대 보호 L24–31](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/integration/contract_cases.py#L24-L31). 이는 입력 검증 실패에 대한 근거이며, 모든 예외 상황의 원자적 트랜잭션까지 보장한다는 뜻은 아니다.

**30초 답변:** 커밋을 추가할 때 유효성을 확인한 뒤 저장소 등록 직전에 두 역색인을 즉시 갱신합니다. 검색 시 전체 커밋을 읽지 않고 작성자·단어로 후보 ID를 바로 찾습니다.

## B5-2-E10

**공식 질의:** `LOG`, `PATH`, `ANCESTORS`에서 사용하는 그래프 탐색 로직을 어떻게 재사용 가능하게 구성했는지 설명할 수 있는가?

같은 커밋 맵을 사용하는 로그·경로·조상 명령 실제 출력. 로컬 PASS.

코드 [graph.py](../../src/mini_git/graph.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

### 직접 확인한 코드 근거 (2026-12-16)

- [CLI 호출 L83–96](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/cli.py#L83-L96): 기본 LOG → parent_first, PATH → shortest_path, ANCESTORS → ancestors를 호출한다. 옵션 LOG는 별도 merge_sort를 사용한다.
- [child_index L6–13](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/graph.py#L6-L13): 공통 커밋 사전에서 부모→자식 목록(역방향 색인)을 만든다. [parent_first L15–30](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/graph.py#L15-L30)와 [shortest_path L40–75](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/graph.py#L40-L75)가 이 함수를 재사용한다.
- [neighbors L33–37](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/graph.py#L33-L37): PATH에서 부모·자식 양쪽 이동을 공통 이웃 함수로 뽑아 거리 계산과 최단 경로 복원 양쪽에서 사용한다.
- [ancestors L78–89](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/graph.py#L78-L89): 조상은 부모 참조만 읽고 스택·방문 집합으로 탐색한다. 세 함수는 같은 읽기 전용 `Mapping[str, Commit]`을 입력받지만, 서로 다른 알고리즘을 하나의 함수로 억지로 통합하지 않는다.

**시험 근거:** [부모 우선·최단 경로 L20–41](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/unit/algorithm_cases.py#L20-L41), [조상 중복 방지 L82–86](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/unit/algorithm_cases.py#L82-L86), [CLI 통합 실행 L16–28](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/e2e/process_cases.py#L16-L28). 실제 단위 시험과 CLI 통합 시험으로 각각의 결과를 확인했다.

**30초 답변:** 저장소와 CLI에서 그래프 알고리즘을 분리했습니다. LOG와 PATH는 같은 child_index를 사용하고 PATH 내부는 neighbors를 재사용합니다. ANCESTORS는 같은 커밋 사전의 부모 정보만 사용하므로 각 탐색 목적을 분리하면서 코드 중복을 줄였습니다.

## B5-2-E11

**공식 질의:** 주요 함수/클래스에 docstring/주석을 어떤 기준으로 작성했는지 설명할 수 있는가?

문서 문자열과 실행 안내를 수동 검토했다. Python 3.10.22·3.12.3에서 저장소 진입점과 금지 API 소스 검사 PASS.

코드 [cli.py](../../src/mini_git/cli.py) · [시험 지도](../../tests/README.md) · [버전별 실행 근거](../progress.md#단계-07-후속-실제-시험)

### 직접 확인한 코드 근거 (2026-12-16)

문서 문자열(Docstring)은 클래스/함수의 목적·입력/반환·오류·조건처럼 호출자가 알아야 할 약속을 설명하고, 주석(Comment)은 코드만으로 이유가 명확하지 않은 설계 선택과 예외 상황을 설명한다.

| 작성 기준 | 실제 소스 근거 |
|---|---|
| 클래스의 책임과 불변성 | [Commit/Repository L9–21](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L9-L21) |
| 입력 검증 및 갱신 조건 | [add_commit L62–82](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L62-L82) |
| 조회 결과와 오류 | [_next_hash/get L50–60](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L50-L60) |
| 최단 경로 동률·반환 조건 | [shortest_path L40–75](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/graph.py#L40-L75) |
| 정렬 안정성·복잡도·원본 비변경 | [merge_sort L6–25](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/sorting.py#L6-L25) |
| 색인에서 작은 후보부터 처리하는 이유 | [keyword_ids L25–38](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/search_index.py#L25-L38) |
| CLI 입력 검증 및 기본/옵션 LOG 구분 이유 | [execute L32–36](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/cli.py#L32-L36), [LOG 분기 주석 L83–87](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/cli.py#L83-L87) |

**검증 구분:** 위 문서 문자열·설명 주석을 현재 코드에서 직접 읽어 확인했다. [소스 제약 시험 L6–25](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/unit/source_cases.py#L6-L25)은 허용된 import와 표준 정렬 API 금지, Python 3.10 문법을 검사한다. 문서 문자열 내용 자체를 자동 채점하는 시험은 아니다. 별도 수동 검토가 문서화 기준의 실제 근거이다.

**30초 답변:** 클래스와 핵심 함수에는 무엇을 책임지고 어떤 값을 반환하며 무엇을 검증하는지 문서 문자열로 적었습니다. 주석에는 동률 처리, 검증 후 저장, 탐색 방향처럼 그 코드를 왜 그렇게 작성했는지 설명했습니다.

## B5-2-E12

**공식 질의:** 커밋 그래프가 왜 DAG여야 하는지, 사이클이 생기면 어떤 문제가 발생하는지 설명할 수 있는가?

기존 부모 조건과 별도 주입한 순환 그래프 오류. 로컬 PASS.

코드 [repository.py](../../src/mini_git/repository.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

### 재평가 #12 보완 — DAG가 필요한 이유와 기록 불변성

**현재 구현 근거:** [Commit, Repository, add_commit](../../src/mini_git/repository.py), [parent_first / ancestors](../../src/mini_git/graph.py). 공식 E12는 DAG가 필요한 이유를 설명하는 항목이다.

```text
정상 자식→부모: C -> B -> A (A 먼저 생성, 그 뒤 B, 그 뒤 C)
비정상 사이클:   A -> B -> A (서로 상대를 부모라고 주장)
```

1. DAG는 방향이 있고 순환하지 않는 그래프이다. 브랜치 분기나 다중 부모를 허용하면서 커밋의 생성 선후와 조상 관계를 보존한다.
2. 임의 커밋의 생성 순번을 r이라고 하면, Repository.add_commit()은 이미 존재하는 부모만 허용하고 이후 새 커밋에 고유 ID를 발급한다. 따라서 모든 자식→부모 간선에서 부모의 생성 순번이 작다. 이를 반복해 시작 커밋으로 되돌아갈 수 없다. 타임스탬프가 뒤늦거나 서로 같아도 생성 순번의 논리는 적용된다.
3. A와 B가 순환하면 A는 B보다 앞서야 하고 B도 A보다 앞서야 한다. 칸의 위상 정렬(Kahn's topological sort)은 두 커밋의 남은 부모 수가 모두 1이므로 두 노드를 출력할 수 없다. 실제 `parent_first()`는 최종 개수가 다르면 `ValueError('cycle detected')`를 발생시킨다.
4. 조상 탐색은 과거를 찾는데 사이클이 있으면 조상 관계의 의미가 깨진다. 방문 집합이 없다면 무한 반복도 가능하다. 현재 `ancestors()`는 시작 ID와 방문 ID를 기억해 무한 순환과 중복은 막지만, 애초에 정상 저장소에 사이클이 없어야 한다. PATH의 양방향 탐색은 탐색 규칙이므로 커밋 DAG 자체의 방향과 구별한다.
5. 이력 불변성(Immutability): `Commit`은 frozen dataclass이며 부모는 tuple, 커밋 사전은 MappingProxyType으로 읽기 전용 조회를 제공한다. 정상 API에는 기존 Commit/부모 목록을 수정하는 메서드가 없으며 새 커밋을 등록한 후 현재 브랜치 끝만 이동한다. author의 변경도 기존 Commit.author를 바꾸지 않는다. INIT으로 이력을 비울 수 있고 메모리 데이터이므로 영속 저장·악의적인 내부 객체 수정 방지·실제 Git 콘텐츠 해시 무결성까지 보장한다는 의미는 아니다.

**실제 시험 위치:** [불변 객체와 부모 유효성](../../tests/unit/repository_cases.py#L10-L46), [사이클 오류와 모든 부모 선행 검사](../../tests/unit/algorithm_cases.py#L20-L33), [읽기 전용 저장소](../../tests/integration/contract_cases.py#L33-L64). 문서 설명과 이미 구현된 검증 조건이 일치한다.

**발표 답변:** 커밋은 이전 작업 이력을 부모로 참조해야 하므로 DAG로 기록합니다. 사이클이 있다면 서로의 부모가 되어서 부모 우선 로그를 만들 수 없습니다. 생성된 커밋은 불변 객체이고 기존 부모만 허용하기 때문에 이력의 선후 관계가 보존됩니다. 브랜치는 가리키는 위치만 변경합니다.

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

### 직접 확인한 코드 및 실제 측정 근거 (2026-12-16)

V는 커밋 개수, E는 부모-자식 연결 수, k는 검색 결과 개수이다. ID·토큰 길이가 일정하다고 가정한 분석이며 문자열·출력 비용은 별도로 고려한다.

| 병목 예상 위치 | 실제 처리와 비용 | 개선 방향(제안, 미구현) |
|---|---|---|
| [child_index/parent_first L6–30](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/graph.py#L6-L30) | 매 호출 자식 목록 재생성, 위상 정렬 O(V+E) | 자식 색인 증분 유지, 부분 조회 허용 시 페이지 출력 |
| [shortest_path L40–75](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/graph.py#L40-L75) | 자식 색인 재구축 + 너비 우선 탐색(BFS) O(V+E) | 자식 색인 재사용, 반복 경로 캐시·무효화 |
| [ancestors L78–89](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/graph.py#L78-L89) | 부모 방향 접근 범위 O(Vr+Er), 최악 O(V+E) | 동일 상태의 반복 요청만 캐시 |
| [옵션 LOG L83–87](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/cli.py#L83-L87), [merge_sort L6–27](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/sorting.py#L6-L27) | 전체 병합 정렬 평균/최악 O(V log V) | 새 커밋·초기화 시 정렬 캐시 갱신; 제한 조회라면 별도 정렬 색인 |
| [keyword_ids L25–38](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/search_index.py#L25-L38) | 단일 단어 평균 O(1+k), 여러 단어는 후보 비교 비용 추가 | 흔한 키워드·구문 후보 크기 측정 및 처리 개선 |

**기존 실제 측정 기록:** [분기·합류 그래프](../evidence/final-preparation.md#분기합류-성능)에서 제품 API로 다이아몬드 반복 그래프를 구성하고, 예열 후 7회 중앙값(ms)을 측정했다. 그래프 구축 및 터미널 출력 비용은 제외했다.

| 커밋 | 간선 | LOG (ms) | PATH (ms) | ANCESTORS (ms) |
|---:|---:|---:|---:|---:|
| 100 | 132 | 0.031446 | 0.102061 | 0.011897 |
| 1,000 | 1,332 | 0.356176 | 1.082399 | 0.118305 |
| 10,000 | 13,332 | 4.113114 | 12.157955 | 1.488588 |

1,000→10,000에서 약 11.5배/11.2배/12.6배 증가했다. 선형 그래프 [기존 100→1,000 실측](../progress.md#검색-및-10배-입력-실측)에서는 날짜 정렬 LOG 0.260→2.834ms, 전체 순회 0.012→0.123ms였지만 한 건의 역색인 조회는 표시 정밀도에서 0.001ms로 같았다. 특정 환경·데이터 형태의 이전 실제 시험이며 이번 문서 수정에서 시간과 메모리를 새로 측정하지 않았다.

**재현:** 저장소 루트에서 `python3 -B scripts/benchmark_branches.py` 실행. [그래프 구성·정확성·측정 코드 L13–70](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/scripts/benchmark_branches.py#L13-L70). 결과를 단순 합산하거나 모든 운영 환경에 일반화하지 않는다. 확장 시 저장소 크기·반복 요청·결과 출력량도 따로 측정해야 한다.

**30초 답변:** 커밋이 10배 늘면 그래프 전체 탐색과 전체 정렬의 시간이 증가합니다. 기존 시험에서 이를 확인했고, 반복 자식 색인 구축을 줄이고 캐시를 적용하며 필요한 범위의 출력만 허용하는 방향으로 개선할 수 있습니다.

### 재평가 #17 보완 — 10만 건 실측·인덱스 분산 구체 설계

기준 소스 커밋: [`3a7d310349014df97b612caf5e05efb9f83fb0b4`](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/commit/3a7d310349014df97b612caf5e05efb9f83fb0b4). 2026-12-16 KST ChatGPT 클라우드 Python 3.12.16에서 기준 커밋의 해당 구현 및 [기존 측정 스크립트](../../scripts/benchmark.py)를 그대로 가져와 독립된 임시 폴더에서 다음 명령을 실제 실행했다. 사용자 iMac/WSL2를 사용하지 않았다.

```bash
python3 -B scripts/benchmark.py --sizes 10000 100000 --repeats 7
```

**실제 출력** (종료 코드 0, 7회 중앙값, 1회 예열, 그래프 구축 및 터미널 출력 시간은 탐색 측정에서 제외; 각 키워드/작성자 결과 전체 순회와 일치):

```text
Python 3.12.16; median of 7 measured calls
N,scenario,results,index_ms,scan_ms
10000,unique,1,0.000892,7.815163
10000,common,10000,0.866865,9.033666
10000,login feature,1000,1.202299,7.439768
10000,absent,0,0.000851,7.360438
10000,author Bob,1000,0.060562,0.251188
10000,MEMORY_KiB,7824.7,7825.0
10000,GRAPH_LOG_PATH_SORT_ms,4.569729,17.577407,23.859082
100000,unique,1,0.000791,101.005718
100000,common,100000,22.747769,98.695622
100000,login feature,10000,15.341621,90.125211
100000,absent,0,0.000901,103.670669
100000,author Bob,10000,1.012464,22.105677
100000,MEMORY_KiB,85082.7,85083.1
100000,GRAPH_LOG_PATH_SORT_ms,261.484691,552.855150,359.917142
```

1만→10만 건(10배)에서 LOG 57.2배, PATH 31.5배, 작성자 정렬 15.1배, 흔한 키워드 검색 26.2배, 생성 후 추적 메모리 10.9배 증가했다. 희소 키워드 한 건은 0.000892→0.000791ms로 거의 같은 수준이다. 선형 그래프 한 환경의 관측이며 이론 복잡도와 동일 배수를 보장하지 않는다. CPU·캐시·할당과 출력량의 기여는 이번에 분리 측정하지 않았으므로 원인을 확정하지 않는다. 메모리는 tracemalloc의 Python 할당 추적값이며 RSS가 아니다. 기존 [분기 그래프](../evidence/final-preparation.md#분기합류-성능) 실측은 별도 조건으로 보존한다.

**대규모 병목 및 구체적인 자료구조 개선 설계(REFERENCE; 현재 제품에는 적용하지 않음):**

| 병목 | 현재 동작 | 개선 방법 | 한계/검증 |
|---|---|---|---|
| 그래프 자식 색인 | child_index() 매번 전체 V,E 구축 | 부모→자식 인접 목록을 커밋 추가 때 증분 갱신 | 방문 및 전체 출력 O(V+E) 자체는 남는다; INIT/추가 후 정확성 비교 |
| 검색 포스팅 목록 | 각 keyword마다 ID→토큰 튜플 참조 사전, author마다 ID 목록 | 등록 순번 기반 가변/압축 정수 포스팅 목록, 커밋별 중앙 토큰 저장 | 구문 순서 및 등록 순서를 유지하고 교집합의 정확성 확인 |
| 인덱스 분산 | 단일 색인 사전 | 키별 안정 해시 라우팅과 S개 파티션 | 균등 분포 가정일 때 평균 부담 ~1/S, 총량은 줄지 않음; 편중 관측 |
| 핫 키 | common 같은 고빈도 단어가 큰 한 목록을 가짐 | 해당 키만 ID 범위별 여러 조각에 분산, 관련 조각 병렬 조회 및 순서 병합·중복 제거 | 전체 k건 반환 시 최소 O(k); 부가 네트워크·병합 비용 |
| 전체 정렬/출력 | 모든 커밋 O(V log V) 병합 정렬 | 버전별 캐시 또는 허용된 범위·페이지 조회용 색인 | 기본 전체 출력 계약을 바꾸지 않고 일관성과 동률을 확인 |

**샤딩 도식(설계 예시, 실제 저장소 구조 아님):**

```mermaid
flowchart LR
  Q["keyword:login / author:Alice"] --> H["stable hash(key) % S"]
  H --> S0["색인 파티션 0"]
  H --> S1["색인 파티션 1"]
  H --> S2["색인 파티션 2"]
  H --> S3["색인 파티션 3"]
  S0 --> C["후보 ID"]
  S1 --> C
  S2 --> C
  S3 --> C
  C --> T["커밋 메타데이터 / 구문 검사"]
  T --> R["등록 순서로 결과 반환"]
```

키워드는 소문자 정규화 후 `keyword:` 접두사를 붙이고, 작성자는 정확한 이름과 `author:` 접두사를 사용한다. 같은 키는 안정적인 해시(프로세스마다 바뀌는 Python 기본 hash 사용 지양)를 통해 일관된 파티션에 연결한다. 라우팅용 해시는 커밋 식별자 생성과 별개다. 핫 키는 ID 구간별 추가 분할로 해당 포스팅을 여러 파티션에 나눈다. 예: 등록 순번 1~25,000, 25,001~50,000, 50,001~75,000, 75,001~100,000. 키워드별 조각 위치를 메타데이터로 기록하고 전역 후보 수를 계산해 가장 좁은 후보부터 교집합을 수행한 다음 원래 연속 토큰 조건을 확인한다. 병렬 병합 시 등록 순번을 사용해 현재 순서(단순 ID 문자열 순서와 다를 수 있음)를 유지한다.

갱신 일관성을 확보하려면 신규 커밋과 모든 색인 조각이 같은 저장소 세대/버전에서 조회되도록 등록 완료 시점을 관리하고 INIT은 이전 세대 전체를 무효화한다. 파티션 장애 시 부분 검색을 성공으로 위장하지 않는다. 파티션 수 변경은 재배치 기간 중 중복/누락 검증이 필요하다. 단일 프로세스 미션에 네트워크·분산 서비스를 추가하지 않으며 이는 향후 설계로만 다룬다.

**검증 계획:** 동일 데이터·동일 순서에서 이전 방식과 개선 방식의 모든 결과 일치, 희소/고빈도/구문/없는 단어/작성자 검색, 중복 없이 등록 순서 보존, 초기화, 오류 시 이전 상태 보존, 10만 건 이상에서 처리 지연과 최고 메모리·입력 갱신 비용·파티션별 부하 측정. 실제 샤딩 구현과 성능 개선은 미실행이므로 PASS로 기록하지 않는다.

**발표 답변:** 10만 건에서는 전체 그래프 재구축, 전체 정렬, 고빈도 키워드와 색인 메모리의 병목이 커집니다. 자식 목록을 증분 갱신하고 키워드와 작성자 색인을 안정 해시로 분산하겠습니다. 핫 키는 ID 범위별 추가 분산이 필요하며 모든 결과를 반환하는 비용은 남으므로 검증을 함께 해야 합니다.

## B5-2-E18

**공식 질의:** `PATH`의 간선 정의를 “부모 방향만 허용”으로 바꾸면 결과가 어떻게 달라지고, 구현은 무엇을 바꿔야 하는지 설명할 수 있는가?

형제 커밋 PATH와 부모만 따라가는 ANCESTORS 출력으로 방향 변경 설명. 현재 기능 PASS. 변경 조건의 설명은 REFERENCE.

코드 [graph.py](../../src/mini_git/graph.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

### 직접 확인한 현재 코드와 변경 조건의 설계 근거 (2026-12-16)

현재 [neighbors L33–37](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/graph.py#L33-L37)는 부모와 자식을 모두 반환한다. [shortest_path L40–75](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/graph.py#L40-L75)는 도착점에서 양방향 BFS로 거리를 계산하고 출발점에서 거리가 줄어드는 이웃을 선택한다. [ancestors L78–89](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/graph.py#L78-L89)는 부모 방향만 허용하는 현재 실제 비교 사례이다.

```text
B -> A <- C   (자식 B,C가 공통 부모 A를 참조)
```

| 요청 | 현재 양방향 PATH | 부모 방향만 허용하는 경우(기대값) |
|---|---|---|
| B → C | B→A→C | No path |
| B → A | B→A | B→A |
| A → B | A→B | No path |
| A → A | A | A |

**구현 변경 전략:** 기존 방향을 바꾸는 확장 요구사항의 설계다.

1. 도착점 기반 거리 계산을 유지하면, 허용 간선이 자식→부모인 그래프에서 역방향 BFS는 도착점부터 자식만 탐색한다(`children[current]`).
2. 경로 복원은 출발점부터 `nodes[current].parents` 중 거리 값이 1 감소하는 후보만 선택한다. 최단 경로 동률은 기존 화살표 포함 문자열 사전순 비교 규칙을 유지한다.
3. 출발점과 도착점 유효성, 동일 노드, 연결 없음, 다중 부모·동률을 검증한다. 또는 출발점 BFS와 부모 전용 경로 복원으로 재설계할 수 있다.
4. 단순히 `neighbors()`의 자식 반환 한 줄만 지우면 역방향 BFS가 잘못되므로 금지한다.

**현재 시험 근거:** [양방향·동률·단절 L35–51](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/unit/algorithm_cases.py#L35-L51), [부모 전용 ANCESTORS L82–86](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/unit/algorithm_cases.py#L82-L86), [CLI 예제 L16–28](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/e2e/process_cases.py#L16-L28). 위 표의 변경 조건은 설계상 기대값이며 제품 CLI의 새로운 실행 결과가 아니다. 원래 미션은 무방향 PATH를 요구하므로 변경하지 않았다([원문](../mission.md#457-path-commit1-commit2)).

**30초 답변:** 부모 방향만 허용하면 공통 조상에서 형제나 자식으로 내려갈 수 없어 형제 간 경로가 사라집니다. 현재 역방향 BFS는 자식 링크로, 경로 복원은 부모 링크로 나눠 변경하겠습니다.

## B5-2-E19

**공식 질의:** `LOG --sort-by=author` 요구사항이 “부모-자식 선후도 유지”로 강화된다면, 어떤 전략으로 해결할지 설명할 수 있는가?

Zara 부모와 Alice 자식의 순서 충돌 예제로 우선순위 위상 정렬 설명. 현재 기능 PASS. 변경 조건의 설명은 REFERENCE.

코드 [graph.py](../../src/mini_git/graph.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

### 직접 확인한 현재 코드와 변경 조건의 설계 근거 (2026-12-16)

현재 [SORT_KEYS L13–16](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/cli.py#L13-L16)와 [LOG 분기 L83–87](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/cli.py#L83-L87)에 따라 옵션 LOG는 작성자 이름 기준 병합 정렬, 기본 LOG는 [parent_first L15–30](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/graph.py#L15-L30) 위상 정렬이다. [merge_sort L6–27](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/sorting.py#L6-L27)는 같은 작성자일 때 등록 순서 유지(안정 정렬)하지만 다른 작성자 간 부모 선후는 보장하지 않는다.

**실제 시험:** [작성자와 부모 순서 충돌 검증 L95–109](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/unit/algorithm_cases.py#L95-L109). Zara 부모, Alice 자식, 별도 Alice 커밋을 구성하여 기본 LOG와 작성자·날짜 정렬의 요구사항이 다름을 검증한다.

**강화 조건의 전략(미구현):** 우선순위 위상 정렬(Priority Topological Sort). 아래 Bob 독립 노드는 별도의 설명용 가상 사례다.

```text
Zara 부모 P -> Alice 자식 C  (부모가 먼저 출력되어야 함)
Bob 독립 노드 B
초기 후보: B(Bob), P(Zara) -> B 출력
다음 후보: P(Zara) -> P 출력, C 후보 등록
다음 후보: C(Alice) -> C 출력
예상 순서: B, P, C
```

- 칸(Kahn)의 알고리즘에서 출력되지 않은 부모 수가 0인 커밋만 후보로 둔다.
- 후보 중 (작성자 이름, 등록 순번)이 작은 것을 선택하고 그 자식의 남은 부모 수를 감소시킨다.
- 최소 힙(Min Heap, 가장 작은 우선순위를 빠르게 꺼내는 구조)을 직접 구현하면 O(E+V log V), 추가 공간 O(V+E)로 처리할 수 있다. 후보를 선형 탐색하는 단순 구현은 최악 O(E+V²)이다.
- 모든 간선의 부모 선행, 전체 노드 한 번 출력, 같은 작성자 동률, 다중 부모, 순환 오류를 확인해야 한다.
- 부모 Zara와 자식 Alice처럼 전체 작성자 오름차순과 선후가 충돌하면 둘을 동시에 만족할 수 없다. 부모 우선이 절대 조건이고, 그 안에서 현재 가능한 후보의 작성자를 우선한다.

새 강화 조건은 현재 제품에 적용하지 않았다. 표준 정렬 API 금지와 현재 LOG 동작은 유지한다.

**30초 답변:** 기본 위상 정렬에서 부모가 모두 출력된 커밋만 후보로 삼고, 그중 작성자 이름이 가장 앞서는 것을 출력하겠습니다. 부모 우선 조건을 먼저 지키면서 가능한 이름순을 얻는 방식입니다.

## B5-2-E20

**공식 질의:** 해시 생성 방식을 카운터 기반 ↔ 난수 기반으로 바꿀 때 테스트/재현성/디버깅에 미치는 영향을 설명할 수 있는가?

기존 카운터 재현성과 충돌 검사를 근거로 난수 생성 시 시험 전략 설명. 현재 기능 PASS. 변경 조건의 설명은 REFERENCE.

코드 [repository.py](../../src/mini_git/repository.py) · [시험 지도](../../tests/README.md) · [실행 근거](../progress.md#단계-08-평가-id별-근거)

### 직접 확인한 현재 코드와 변경 조건의 설계 근거 (2026-12-16)

[카운터와 초기화 L23–34](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L23-L34) 및 [ID 생성 및 조회 L50–60](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/src/mini_git/repository.py#L50-L60)에서 카운터 증가, 문자열 포맷, 기존 키 중복 검사 후 반환을 확인했다. [충돌 및 재초기화 시험 L48–68](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/46a98832c5cb3dfd78099ebfd0566e17e44bf73b/tests/unit/repository_cases.py#L48-L68)은 새 Repository에서 첫 ID 재현, 중복 후보 건너뛰기, 한 세션에서 INIT 후 ID 이어지기를 확인한다.

| 관점 | 카운터 기반(현재) | 난수 기반(가정) |
|---|---|---|
| 동일한 새 세션 | 같은 생성 순서에서 같은 ID | 별도 제어 없으면 다른 ID |
| 테스트 | 고정 ID 또는 반환 ID 검증 | 반환 ID 사용, 결정적 생성기 주입 |
| 재현·디버깅 | 생성 순서를 ID로 쉽게 추정 | ID와 부모 관계·입력 기록 필요 |
| 충돌 | 카운터+기존 키 검사 | 생성 후 기존/이미 발급한 ID 확인 및 재시도 |
| 보장 범위 | 현재 세션, 암호학적 해시 아님 | 충분한 ID 공간이 있어도 충돌 가능성을 검사해야 함 |

**난수 방식 설계(미구현):** 실제 운영에서는 충분히 큰 난수 공간의 식별자 후보를 만들고 세션 전체 발급 ID 집합에 없으면 사용한다. 같은 세션에서 INIT이 이력을 비워도 발급 집합은 유지한다. 최대 재시도 횟수를 두고 실패를 명시한다. 시험에서는 예를 들어 A, A, B를 반환하는 가짜 생성기를 주입하여 첫 A 발급, 두 번째 A 충돌, B 발급을 확인한다. 실제 PATH/ANCESTORS 입력은 고정 ID 대신 실제 생성된 ID를 사용한다. 생성기 주입 및 난수 방식 자체는 제안으로, 현재 실행 근거로 표기하지 않는다. 날짜도 고정해야 전체 커밋 메타데이터를 재현할 수 있다.

**30초 답변:** 카운터는 같은 새 세션과 동일한 생성 순서에서 ID가 재현되어 테스트와 디버깅이 쉽습니다. 난수를 쓰면 충돌 재시도와 세션 전체 중복 방지가 필요하며, 시험에서는 결정적 생성기를 주입하거나 실제 반환 ID를 사용해야 합니다.

### 재평가 화면 #18 보완 — 카운터·난수와 시험 재현성

재평가 화면의 #18은 **해시 생성 방식의 차이**라는 질문으로, 공식 체크리스트 E20에 해당한다. 공식 E18(PATH 방향 변경)의 질문·번호는 바꾸지 않는다. [Repository._next_hash와 reset](../../src/mini_git/repository.py) 및 [기존 충돌/재초기화 시험](../../tests/unit/repository_cases.py#L48-L68)을 다음 표와 연결한다.

| 관점 | 카운터(현재) | 난수(가정) |
|---|---|---|
| 예시 | c000001, c000002 | 8f1a..., b203... (예시) |
| 동일한 입력의 재현 | 새 세션과 같은 커밋 생성 순서에서 ID 일치 | 제어하지 않으면 ID가 달라질 수 있음 |
| 시험 기대값 | 고정 ID 가능, 반환 ID로 관계 검사도 가능 | 반환 ID를 저장해 관계 검증; 고정 시드/결정적 주입으로 반복 제어 |
| 충돌 | 이미 존재하는 ID 검사 후 다음 카운터 | 발급 ID 전체 집합, 중복 후보 재시도, 제한 초과 실패 |
| INIT | 카운터 유지 | 같은 세션의 발급 집합을 유지해야 과거 ID 재사용 방지 |
| 디버깅 | 순번으로 발생 순서 추적 | 실행 ID·입력·부모 ID 로그로 추적 |

구체적 예시: 새 세션에서 INIT Alice, COMMIT a, COMMIT b를 두 번 별도로 실행하면 두 실행 모두 새 ID가 c000001·c000002가 된다. 난수 방식이라면 테스트에서 `first = repo.commit("a")`, `second = repo.commit("b")`로 실제 반환값을 저장하고 `second.parents == (first.hash,)` 같은 관계를 검증한다. 결정적 테스트 생성기에서 A,A,B를 순서대로 공급하면 첫 A 발급, 다음 A 충돌 후 B 발급을 검증해야 한다. 시각도 고정할 경우 전체 메타데이터 재현 가능성을 높인다. 고정 시드는 테스트 전용이며 운영 난수에서 예측 가능성을 요구하지 않는다.

현재 코드는 세션 내 ID를 순차 발급하는 교육용 구조이며 콘텐츠 암호학적 해시와 다른 개념이다. 난수 기반은 확장 설계이며 신규 기능 시험을 성공한 것으로 기록하지 않는다.

**발표 답변:** 카운터 방식은 명령 생성 순서가 같으면 같은 ID여서 테스트 기대값을 고정하기 쉽습니다. 난수 방식의 ID는 실행마다 달라질 수 있어 반환값으로 그래프 관계를 검증하거나 시험용 고정 생성기를 사용합니다. 충돌 재시도와 발급 기록, 시간 고정도 필요한 부분입니다.

