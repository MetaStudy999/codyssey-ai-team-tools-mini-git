# B5-2 실전 평가 현장 안내

평가 추적 ID로 검색하여 핵심 답변 → 기술 설명 → 근거 → 재현 → 심화 순으로 확인한다. 실제 근거 없는 항목은 미검증이라고 답한다.

[공식 평가](criteria.md) · [추적표](traceability.md) · [실제 로컬 결과](../progress.md#단계-07-후속-실제-시험). 학습자 직접 재현과 공식 채점은 `NOT_VERIFIED`다.

[20문항 핵심 답변](quick-review.md) · [최신 시험/시연 증거](../evidence/final-preparation.md) · [독립 검증 지시문](independent-verification.md)

**긴급 재평가 9문항:** [E07~E11 및 E17~E20 직접 근거 색인](evidence.md#긴급-재평가-9개-문항-직접-근거-색인-2026-12-16) — 실제 코드 줄, 자동 시험 로그, 기존 성능 실측, 조건 변경 설계 및 발표 답변을 한 곳에서 확인한다. 공식 평가 질문과 기존 기능은 유지한다.

## 사전 점검

Python 3.10 이상, 실행 진입점·현재 커밋 확인 후 새 메모리 세션과 가상 데이터 사용. sorted()/list.sort() 등 표준 정렬 API 및 그래프 전용 라이브러리 금지. 저장소 루트에서 `python3 main.py`로 실행한다.
코드/증거 검색 10초, 재현 시작 30초는 자체 훈련 목표이다. 실제 hash를 사용하고 테스트 그래프를 미리 준비한다. 실패 시 입력·로그 보존, 새 세션으로 복구. 실제 확보한 대체 캡처만 사용한다.

[문항별 학습자 재현·설명 체크리스트](checklist.md) · [모의 평가 질문](rehearsal.md) · [CLI 시연 절차와 실제 로그](../presentation/demo.md)

### 입문자가 먼저 이해할 전체 구조

Mini Git은 실제 Git 전체를 복제한 프로그램이 아니다. 파일 내용·변경 내역·원격 전송까지 관리하는 것이 아니라, 메모리 안에서 커밋의 메타데이터(식별자, 메시지, 작성자, 시각, 부모 관계)를 관리하는 자료구조·알고리즘 학습용 프로그램이다.

| 용어 | 영어·약어 | 쉬운 의미 |
|---|---|---|
| 커밋 | Commit | 작업 시점의 이력 기록 |
| 브랜치 | Branch | 독립적인 작업 줄기의 마지막 커밋을 가리키는 이름 |
| 현재 브랜치 | HEAD | 현재 선택된 브랜치 이름 |
| 커밋 식별자 | Hash / ID | 커밋을 구별하는 번호(이 미션은 순번 기반 ID) |
| 부모·자식·조상 | Parent / Child / Ancestor | 직접 이전 커밋, 직접 이후 커밋, 부모를 반복해서 따라간 모든 이전 커밋 |
| 노드·간선 | Node / Edge | 데이터 하나와 데이터 사이의 연결 |
| 방향성 비순환 그래프 | Directed Acyclic Graph, DAG | 방향이 있고 순환하지 않는 그래프 |
| 너비 우선 탐색 | Breadth-First Search, BFS | 가까운 곳부터 탐색 |
| 깊이 우선 탐색 | Depth-First Search, DFS | 한 방향으로 깊게 탐색 |
| 역색인 | Inverted Index | 검색어에서 해당 데이터의 ID를 찾는 목록 |
| 병합 정렬 | Merge Sort | 데이터를 나누고 정렬하며 합치는 알고리즘 |

```mermaid
flowchart TD
  U["사용자: 명령 입력"] --> CLI["main.py → cli.py: 입력 검증"]
  CLI --> R["repository.py: 커밋·브랜치·HEAD·작성자"]
  CLI --> G["graph.py: LOG·PATH·ANCESTORS"]
  CLI --> S["sorting.py: 날짜·작성자 정렬"]
  R --> I["search_index.py: 역색인"]
  G --> R
  S --> R
  R --> CLI
```

| 실제 소스 | 책임 |
|---|---|
| [main.py](../../main.py) | 프로그램 진입점 |
| [cli.py](../../src/mini_git/cli.py) | 명령줄 인터페이스(CLI), 명령 검증 및 호출 |
| [repository.py](../../src/mini_git/repository.py) | 커밋, 브랜치, HEAD, 작성자 및 ID 관리 |
| [graph.py](../../src/mini_git/graph.py) | 부모 우선 정렬, 최단 경로, 조상 탐색 |
| [search_index.py](../../src/mini_git/search_index.py) | 작성자·키워드 검색 |
| [sorting.py](../../src/mini_git/sorting.py) | 기본 정렬 API 없이 직접 구현한 안정 병합 정렬 |

### 처음부터 실행하기

기존 복제본이 없다면 터미널에서 실행한다.

```bash
git clone https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git.git
cd codyssey-ai-team-tools-mini-git
python3 --version
git rev-parse HEAD
python3 main.py
```

`mini-git>` 프롬프트가 나타나면 아래 통합 예제를 한 줄씩 입력한다. 이미 복제한 저장소가 있으면 clone 대신 그 디렉터리에서 실행한다. 별도의 일반 터미널로 돌아온 후 자동 시험을 실행하는 명령은 `python3 -B -m unittest -v`이다.

**주의:** 이 제품은 메모리에서 동작한다. 종료하면 세션 데이터가 사라진다. 같은 프로세스에서 INIT을 재실행하면 이력이 비워지지만 카운터는 유지된다. 아래 고정 ID 예제는 반드시 새 프로세스에서 시작한다.

### 공통 실습: 4개 커밋과 3개 브랜치

모든 문항에서 같은 그래프를 기준으로 설명한다. 명령은 `mini-git>` 뒤에 입력한다. island는 첫 커밋 전에 만들어 연결되지 않은 별도 루트를 시연한다.

```text
INIT Alice
BRANCH island
COMMIT "Initial commit"
BRANCH feature
SWITCH feature
COMMIT "Add login"
SWITCH main
COMMIT "Add payment"
SWITCH island
COMMIT "Separate root"
```

```mermaid
flowchart BT
    L["c000002: Add login"] --> P["c000001: Initial commit"]
    R["c000003: Add payment"] --> P
    F["feature"] -.-> L
    M["main"] -.-> R
    S["island"] -.-> I["c000004: Separate root"]
    H["HEAD"] -.-> S
```

실선 화살표는 커밋이 보관하는 자식→부모 참조, 점선은 브랜치/HEAD의 위치이다. 별도 루트 island와 다른 세 커밋은 연결되지 않는다.

| 명령 | 예상 확인 결과 |
|---|---|
| `LOG` | c000001, c000004, c000002, c000003 (각 부모가 자식보다 먼저) |
| `PATH c000002 c000003` | Path: c000002->c000001->c000003 |
| `PATH c000001 c000004` | No path |
| `ANCESTORS c000002` | c000001 |
| `SEARCH login` | Found 1 commits: c000002 |
| `SEARCH --author=Alice` | Found 4 commits |
| `LOG --sort-by=date` | 날짜 오름차순 |
| `LOG --sort-by=author` | 작성자 오름차순(한 작성자이므로 동률 순서 유지) |

위는 따라하기용 예상값이며 새 시험 결과가 아니다. 실제 확보된 유사한 시연 로그는 [CLI 시연](../presentation/demo.md), 기존 자동 시험 및 성능 기록은 [최종 평가 준비](../evidence/final-preparation.md)를 참고한다. 다른 세션에서 ID가 다르면 실제 출력된 ID를 사용한다.

### 학습 순서

1. 커밋·브랜치·HEAD (E01, E02, E07)
2. 방향성 비순환 그래프와 위상 정렬 (E03, E12, E13, E19)
3. 최단 경로와 조상 탐색 (E04, E05, E10, E14, E18)
4. 해시맵과 역색인 (E06, E08, E09, E16)
5. 병합 정렬과 성능, 재현성 (E15, E17, E20)
6. 핵심 함수 문서화 설명 및 직접 리허설 (E11)

각 문항에서 질문 → 기존 핵심 답변 → 입문자용 비유·실제 코드 → 직접 실습 → 30초 설명 순서로 학습한다.

## B5-2-E01

**공식 질의:** `INIT <user_name>` 실행 후 `main` 브랜치/HEAD/현재 사용자 설정이 정상적으로 초기화되어 있는가?

**핵심 답변**

INIT은 main 브랜치와 HEAD, 현재 작성자를 초기화한다. 첫 커밋 전 main의 끝은 None이다.

**학습:** 3·4·10장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R05 / B5-2-T05

[answers](answers.md#b5-2-e01) · [explanations](explanations.md#b5-2-e01) · [evidence](evidence.md#b5-2-e01) · [reproduction](reproduction.md#b5-2-e01) · [expert-qa](expert-qa.md#b5-2-e01)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

**쉽게 이해하기.** 새 프로젝트의 빈 작업 공간을 만들고 기본 작업 줄기와 작성자의 이름을 설정하는 과정이다. 첫 커밋이 아직 없으므로 브랜치의 끝은 `None`이다.

```mermaid
flowchart LR
  H["HEAD = main"] --> B["main → None"]
  R["Repository"] --> H
  R --> A["author = Alice"]
  R --> C["_commits = 빈 사전"]
  R --> I["_index = 빈 검색 색인"]
```

[repository.py](../../src/mini_git/repository.py)의 `Repository.reset()`:

```python
self._commits: dict[str, Commit] = {}
self._branches: dict[str, str | None] = {'main': None}
self._head = 'main'
self.author = author
self._index = SearchIndex()
```

- `_commits`: 커밋 정보가 들어갈 빈 사전(dict).
- `_branches`: main이라는 기본 브랜치; 아직 끝 커밋 없음.
- `_head`: 현재 선택된 브랜치 이름.
- `author`: 현재 작성자.
- `_index`: 키워드·작성자 검색용 빈 색인.

**직접 실습:** 새 프로세스에서 `INIT Alice`를 입력한다.

```text
Initialized repository.
Current branch: main
Current user: Alice
```

**30초 발표 답변:** INIT은 커밋과 브랜치 저장소를 초기화합니다. main의 끝 커밋은 아직 없으므로 None이고, HEAD가 main을 선택합니다. 입력받은 이름을 작성자로 등록하고 검색 색인도 초기화합니다.

**이해 점검:** HEAD와 main의 끝 커밋은 같은 값인가? 아니다. HEAD는 브랜치 이름이고 main의 값은 커밋 식별자 또는 None이다.

## B5-2-E02

**공식 질의:** `BRANCH <name>` 생성 후 `SWITCH <name>`로 전환되며, 이후 `COMMIT`이 해당 브랜치에 반영되는가?

**핵심 답변**

BRANCH는 현재 커밋 참조를 복사하고 SWITCH는 HEAD를 바꾼다. COMMIT은 활성 브랜치의 끝을 옮긴다.

**학습:** 3·4장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R05 / B5-2-T05

[answers](answers.md#b5-2-e02) · [explanations](explanations.md#b5-2-e02) · [evidence](evidence.md#b5-2-e02) · [reproduction](reproduction.md#b5-2-e02) · [expert-qa](expert-qa.md#b5-2-e02)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

**비유:** 공통 프로그램에서 로그인 팀과 결제 팀이 독립적으로 개발한다고 생각하자. BRANCH는 기존 작업을 가리키는 새 이름표를 만들고, SWITCH는 내가 작업할 이름표를 바꾼다. COMMIT은 선택된 브랜치의 끝만 이동시킨다.

공통 실습에서는 초기 커밋 c000001의 두 자식이 생성된다.

```mermaid
flowchart BT
  F["feature"] -.-> C2["c000002: Add login"]
  M["main"] -.-> C3["c000003: Add payment"]
  C2 --> C1["c000001: Initial commit"]
  C3 --> C1
```

[repository.py](../../src/mini_git/repository.py)의 핵심 코드:

```python
# branch(): 현재 브랜치 끝 참조를 복사
self._branches[name] = self._branches[self._head]

# switch(): 현재 브랜치 이름만 변경
self._head = name

# commit(): 현재 브랜치의 끝이 새 커밋의 부모
tip = self._branches[self._head]
node = self.add_commit(message, () if tip is None else (tip,))
self._branches[self._head] = node.hash
```

| 작업 | HEAD | main | feature |
|---|---|---|---|
| 초기 커밋 | main | c000001 | 없음 |
| BRANCH feature | main | c000001 | c000001 |
| SWITCH feature | feature | c000001 | c000001 |
| COMMIT Add login | feature | c000001 | c000002 |
| SWITCH main | main | c000001 | c000002 |
| COMMIT Add payment | main | c000003 | c000002 |

**직접 실습:** 공통 실습의 INIT부터 SWITCH main 후 세 번째 커밋까지 순서대로 입력한다. `[feature c000002] Add login` 및 `[main c000003] Add payment`를 확인한다.

**30초 발표 답변:** BRANCH는 커밋 전체를 복사하지 않고 현재 커밋을 참조하는 새 브랜치를 만듭니다. SWITCH는 HEAD만 변경하고 COMMIT은 활성 브랜치의 끝만 이동시키므로 여러 작업 줄기의 이력을 독립적으로 관리할 수 있습니다.

**이해 점검:** BRANCH만 실행하면 HEAD도 변경되는가? 아니다. SWITCH가 필요하다.

## B5-2-E03

**공식 질의:** `LOG`가 “부모 커밋이 자식 커밋보다 먼저” 출력되도록 동작하는가?

**핵심 답변**

기본 LOG는 모든 부모가 출력된 다음 자식을 출력한다.

**학습:** 5·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R06 / B5-2-T06

[answers](answers.md#b5-2-e03) · [explanations](explanations.md#b5-2-e03) · [evidence](evidence.md#b5-2-e03) · [reproduction](reproduction.md#b5-2-e03) · [expert-qa](expert-qa.md#b5-2-e03)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

**비유:** 건물의 기초 공사보다 1층 공사가 먼저 이루어질 수 없듯, 커밋의 선후 관계를 지키는 순서로 출력해야 한다.

```mermaid
flowchart TD
  A["c000001: 부모"] --> B["c000002: 자식"]
  A --> C["c000003: 자식"]
  I["c000004: 별도 루트"]
```

이 그림은 출력 선후 관계(부모→자식)를 표시한다. 실제 커밋 내부 참조 방향은 반대이다.

**직접 실습:** 공통 실습의 커밋 4개 생성 후 `LOG`를 입력한다. 현재 자료의 예상 출력 순서는 c000001, c000004, c000002, c000003이다. 실제 출력은 각 커밋의 ID, 작성자, 시각, 메시지를 포함한다. 핵심 조건은 모든 부모가 자식보다 먼저 나오는 것이다. 부모 관계가 없는 두 커밋의 상대 순서는 필수 조건이 아니다.

[graph.py](../../src/mini_git/graph.py)의 `parent_first()`가 칸의 위상 정렬(Kahn's Topological Sort)을 수행한다. 상세 알고리즘은 [E13](#b5-2-e13)을 참고한다.

**30초 발표 답변:** 기본 LOG는 날짜순이 아니라 커밋의 부모·자식 선후 관계에 따른 위상 정렬입니다. 출력되지 않은 부모가 없는 커밋만 출력하므로 부모는 항상 자식보다 앞섭니다.

**이해 점검:** 두 형제 커밋의 순서가 바뀌어도 되는가? 부모 우선 조건만 놓고 보면 가능하다.

## B5-2-E04

**공식 질의:** `PATH <a> <b>`가 경로가 있으면 최단 경로를, 없으면 `No path`를 출력하는가?

**핵심 답변**

무방향 너비 우선 탐색(BFS)으로 최소 간선 경로를 찾고 동률은 경로 문자열의 사전순으로 결정한다. 단절 시 `No path`를 출력한다.

**학습:** 6·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R08 / B5-2-T08

[answers](answers.md#b5-2-e04) · [explanations](explanations.md#b5-2-e04) · [evidence](evidence.md#b5-2-e04) · [reproduction](reproduction.md#b5-2-e04) · [expert-qa](expert-qa.md#b5-2-e04)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

**비유:** 역 사이의 이동 횟수가 가장 적은 지하철 길찾기와 같다. 간선 비용이 모두 1이므로 연결 횟수(간선 수)가 최단 거리다.

```mermaid
flowchart LR
  B["출발 c000002"] --- A["공통 부모 c000001"]
  A --- C["도착 c000003"]
  D["분리된 c000004"]
```

**직접 실습:**

```text
PATH c000002 c000003
PATH c000001 c000004
PATH c000001 c000001
```

| 입력 | 예상 결과 |
|---|---|
| 첫 번째 | Path: c000002->c000001->c000003 |
| 두 번째 | No path |
| 세 번째 | Path: c000001 |

없는 ID를 사용하면 No path와 구별되는 Unknown commit 오류가 발생한다.

[graph.py](../../src/mini_git/graph.py)의 `shortest_path()`는 도착점에서 BFS로 거리를 계산한 뒤 출발점에서 거리가 하나씩 감소하는 이웃을 택해 경로를 구성한다. 여러 최단 경로가 있다면 전체 화살표 연결 문자열의 사전순 최소값을 선택한다.

**30초 발표 답변:** 무방향 너비 우선 탐색(BFS)은 가까운 곳을 먼저 탐색하기 때문에 최소 간선 수를 찾을 수 있습니다. 분기 사이에서도 공통 부모를 거쳐 이동할 수 있고, 연결이 없으면 No path를 출력합니다. 동률 경로는 사전순 규칙으로 결정합니다.

**이해 점검:** No path와 Unknown commit의 차이는? 전자는 두 ID가 존재하지만 연결되지 않은 경우, 후자는 존재하지 않는 ID이다.

## B5-2-E05

**공식 질의:** `ANCESTORS <hash>`가 모든 조상을 빠짐없이 출력하는가?

**핵심 답변**

ANCESTORS는 부모 링크로 도달하는 노드를 한 번씩 반환한다.

**학습:** 7·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R09 / B5-2-T09

[answers](answers.md#b5-2-e05) · [explanations](explanations.md#b5-2-e05) · [evidence](evidence.md#b5-2-e05) · [reproduction](reproduction.md#b5-2-e05) · [expert-qa](expert-qa.md#b5-2-e05)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

**비유:** 가계도에서 나의 부모와 조부모를 따라가는 것과 같다. 형제·자식·자기 자신은 조상이 아니다.

```mermaid
flowchart BT
  B["c000002: 나"] --> A["c000001: 부모"]
  C["c000003: 형제"] -.-> A
```

**직접 실습:** 공통 예제에서 `ANCESTORS c000002`는 c000001을 출력한다. `ANCESTORS c000001`은 `(no ancestors)`를 출력한다.

[graph.py](../../src/mini_git/graph.py)의 `ancestors()` 핵심 코드:

```python
seen = {start}
stack = [start]
result = []
while stack:
    for parent in nodes[stack.pop()].parents:
        if parent not in seen:
            seen.add(parent)
            result.append(parent)
            stack.append(parent)
```

- 스택(Stack)은 마지막에 넣은 데이터를 먼저 꺼낸다.
- 방문 집합(Seen Set)은 이미 방문한 커밋을 기억한다.
- 부모 링크만 따라가고 공통 조상을 중복해서 기록하지 않는다.
- 시작 노드는 조상 결과에서 제외한다.

**30초 발표 답변:** ANCESTORS는 스택을 이용해 부모 방향으로 깊이 우선 탐색합니다. 방문 집합을 사용하여 여러 경로로 같은 조상에 도달하더라도 한 번만 출력합니다. PATH와 달리 자식은 탐색하지 않습니다.

**이해 점검:** 두 부모가 하나의 조상을 공유하는 경우? 방문 집합으로 그 공통 조상을 한 번만 반환한다.

## B5-2-E06

**공식 질의:** `SEARCH <keyword>` / `SEARCH --author=<name>` / `LOG --sort-by=date|author`가 요구사항대로 동작하는가?

**핵심 답변**

SEARCH는 역색인을 조회하고 LOG 옵션은 날짜 또는 작성자 기준으로 직접 병합 정렬한다.

**학습:** 8·9·10·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R03 / B5-2-T03; B5-2-R07 / B5-2-T07; B5-2-R10 / B5-2-T10

[answers](answers.md#b5-2-e06) · [explanations](explanations.md#b5-2-e06) · [evidence](evidence.md#b5-2-e06) · [reproduction](reproduction.md#b5-2-e06) · [expert-qa](expert-qa.md#b5-2-e06)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

**검색과 정렬의 차이:** 검색(Search)은 조건에 맞는 자료만 고르는 작업이고, 정렬(Sort)은 자료의 순서를 바꾸는 작업이다.

| 실습 명령 | 공통 예제 결과·의미 |
|---|---|
| `SEARCH login` | Add login 커밋 1개 |
| `SEARCH "ADD LOGIN"` | 대소문자를 무시하여 Add login 1개 |
| `SEARCH --author=Alice` | Alice가 작성한 4개 |
| `LOG --sort-by=date` | 작성 시간 오름차순 |
| `LOG --sort-by=author` | 작성자 이름 오름차순 |

검색어가 여러 단어면 연속된 토큰 순서를 확인한다. 공백이 들어간 검색어·작성자는 따옴표로 묶는다. 작성자 이름은 정확히 일치해야 한다.

```mermaid
flowchart LR
  U["명령"] --> S["SEARCH: 조건 선택"]
  S --> I["역색인 → 해당 ID"]
  U --> L["옵션 LOG: 순서 정렬"]
  L --> M["직접 병합 정렬 → 전체 목록"]
```

[cli.py](../../src/mini_git/cli.py)의 `SORT_KEYS`는 날짜와 작성자를 비교 기준으로 분리한다. 검색은 [search_index.py](../../src/mini_git/search_index.py), 정렬은 [sorting.py](../../src/mini_git/sorting.py)를 사용한다. 기본 LOG의 부모 우선과 옵션 LOG의 정렬은 다른 요구사항이다.

공통 CLI 예제는 작성자가 한 명이므로 작성자별 정렬 차이를 증명할 수 없다. 다른 작성자와 시각, 동률은 [별도 자동 시험](reproduction.md#b5-2-e06)을 확인한다.

**30초 발표 답변:** SEARCH는 작성자 또는 키워드의 역색인으로 필요한 커밋만 찾습니다. 옵션 LOG는 날짜 또는 작성자 기준으로 직접 구현한 병합 정렬을 사용합니다. 기본 LOG의 부모 우선 조건과 옵션 LOG의 정렬 조건은 구분했습니다.

## B5-2-E07

**공식 질의:** 커밋 저장소/브랜치/HEAD/사용자 정보를 어떤 구조로 분리했고, 각 책임을 설명할 수 있는가?

**핵심 답변**

커밋 맵은 ID에서 노드를, 브랜치 맵은 이름에서 끝 커밋을 찾는다. HEAD는 활성 브랜치 이름이다.

**학습:** 2·3·4장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R02 / B5-2-T02; B5-2-R05 / B5-2-T05

[answers](answers.md#b5-2-e07) · [explanations](explanations.md#b5-2-e07) · [evidence](evidence.md#b5-2-e07) · [reproduction](reproduction.md#b5-2-e07) · [expert-qa](expert-qa.md#b5-2-e07)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

**비유:** 사물함 목록과 사물함 안의 물건 목록을 별도로 관리하면 위치 변경과 실제 물건 조회를 구분할 수 있다.

공통 실습 종료 직전의 메모리 구조:

```text
Repository
├─ _commits : dict
│  ├─ c000001 → Commit(Initial commit)
│  ├─ c000002 → Commit(Add login)
│  ├─ c000003 → Commit(Add payment)
│  └─ c000004 → Commit(Separate root)
├─ _branches : dict
│  ├─ main    → c000003
│  ├─ feature → c000002
│  └─ island  → c000004
├─ _head  → island
├─ author → Alice
└─ _index → SearchIndex
```

| 구분 | 자료형·객체 | 책임 |
|---|---|---|
| `_commits` | 사전(dict) | ID → 실제 커밋 객체 |
| `_branches` | 사전(dict) | 이름 → 끝 커밋 ID 또는 None |
| `_head` | 문자열(str) | 현재 브랜치 이름 |
| `author` | 문자열(str) | 현재 작성자 |
| `_index` | SearchIndex | 키워드·작성자 검색 |

[repository.py](../../src/mini_git/repository.py)의 `Commit`은 `@dataclass(frozen=True)`로 정의되어 있으며 다음 필드를 갖는다.

| 필드 | 의미 | 예시 |
|---|---|---|
| hash | 식별자 | c000002 |
| message | 작업 메시지 | Add login |
| author | 작성자 | Alice |
| timestamp | 시간대가 포함된 시각 | 실제 UTC 시각 |
| parents | 부모 ID 튜플(tuple) | ('c000001',) |

**직접 확인:** VS Code에서 `repository.py`의 `reset()`, `branch()`, `commit()`을 읽으며 위 구조를 각 변수에 대응시킨다. `Commit`의 필드와 읽기 전용 사전 속성도 확인한다.

**30초 발표 답변:** 커밋 사전과 브랜치 사전을 구분했습니다. 커밋 ID로 실제 정보를 찾고 브랜치 이름으로 끝 커밋을 찾습니다. HEAD는 브랜치 이름만 저장하므로 브랜치 전환에 커밋 복사가 필요하지 않습니다.

## B5-2-E08

**공식 질의:** 커밋 hash로 빠르게 조회하기 위해 어떤 키-값 구조를 사용했고, 중복/충돌을 어떻게 방지했는지 설명할 수 있는가?

**핵심 답변**

ID를 키로 쓰는 사전에서 커밋을 평균 O(1)에 찾는다. 새 ID는 카운터와 중복 검사로 정한다.

**학습:** 3장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R02 / B5-2-T02

[answers](answers.md#b5-2-e08) · [explanations](explanations.md#b5-2-e08) · [evidence](evidence.md#b5-2-e08) · [reproduction](reproduction.md#b5-2-e08) · [expert-qa](expert-qa.md#b5-2-e08)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

**비유:** 도서관 책 번호를 알면 모든 책을 읽지 않고 필요한 책을 찾아갈 수 있다.

```mermaid
flowchart LR
  Q["조회: c000002"] --> H["커밋 사전(dict)"]
  H --> A["c000001 → Initial commit"]
  H --> B["c000002 → Add login"]
  H --> C["c000003 → Add payment"]
  style B fill:#dcfce7,stroke:#15803d
```

위 그림은 논리적 키-값 관계이며 파이썬 dict의 실제 내부 버킷 배치를 나타낸 것이 아니다.

[repository.py](../../src/mini_git/repository.py)의 조회 및 ID 생성 코드:

```python
def get(self, commit_hash: str) -> Commit:
    return self._commits[commit_hash]

def _next_hash(self) -> str:
    while True:
        self._counter += 1
        candidate = f'c{self._counter:06d}'
        if candidate not in self._commits:
            return candidate
```

사전의 키 조회는 평균 O(1)이다. O(1)은 데이터 수가 증가해도 평균 조회 작업량이 거의 일정하다는 뜻이다. 최악의 경우까지 항상 O(1)이라는 뜻은 아니다.

- **커밋 ID 중복:** 같은 ID로 두 커밋을 만들 경우. 카운터와 기존 ID 검사로 예방한다.
- **사전 내부 해시 충돌:** 서로 다른 키의 해시값·배치 위치가 겹치는 경우. Python dict가 처리한다.
- **이 제품의 hash:** c000001 같은 순번 기반 ID로, 실제 Git의 콘텐츠 기반 암호학적 해시가 아니다.

**직접 확인:** 새 세션에서 두 번 COMMIT하여 ID 증가를 확인한다. 충돌·재초기화 처리는 [자동 시험](reproduction.md#b5-2-e08)과 _next_hash()를 확인한다.

**30초 발표 답변:** 커밋 ID를 키로, 커밋 객체를 값으로 하는 사전을 사용해 평균 O(1)에 조회합니다. 새 ID는 카운터로 생성하고 이미 존재하는 경우 다음 번호를 찾습니다. 사전 내부 해시 충돌과 ID 중복은 다른 문제입니다.

## B5-2-E09

**공식 질의:** 커밋이 추가될 때 역색인(author/keyword)을 어떤 시점에, 어떤 방식으로 갱신하도록 설계했는지 설명할 수 있는가?

**핵심 답변**

커밋을 추가할 때 작성자와 메시지 토큰을 색인한다.

**학습:** 4·8장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R03 / B5-2-T03; B5-2-R05 / B5-2-T05

[answers](answers.md#b5-2-e09) · [explanations](explanations.md#b5-2-e09) · [evidence](evidence.md#b5-2-e09) · [reproduction](reproduction.md#b5-2-e09) · [expert-qa](expert-qa.md#b5-2-e09)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

**비유:** 책 뒤의 찾아보기에서 단어를 찾으면 관련 페이지로 바로 이동할 수 있다.

```mermaid
flowchart LR
  K1["add"] --> C2["c000002"]
  K1 --> C3["c000003"]
  K2["login"] --> C2
  K3["payment"] --> C3
  A["Alice"] --> C2
  A --> C3
```

그림은 두 커밋만 사용한 설명용 예시이다. 실제로는 초기 커밋과 별도 루트도 색인된다.

[search_index.py](../../src/mini_git/search_index.py)의 `SearchIndex.add()`:

```python
words = tuple(commit.message.lower().split())
self._by_author.setdefault(commit.author, []).append(commit.hash)
for word in set(words):
    self._by_keyword.setdefault(word, {})[commit.hash] = words
```

1. 소문자로 정규화하고 공백으로 단어를 분리한다.
2. 작성자별 커밋 ID를 등록한다.
3. 단어별로 후보 커밋 ID와 원래 단어 튜플을 저장한다.
4. set을 사용해 같은 단어를 중복 등록하지 않는다.
5. 원래 순서를 보존하여 연속 구문 검색에 사용한다.

[repository.py](../../src/mini_git/repository.py)의 `add_commit()`은 부모와 시간대의 유효성을 검증한 후 색인과 저장소에 등록한다.

**직접 실습:** `SEARCH login`, `SEARCH "add login"`을 실행하고 두 명령이 같은 커밋을 찾는지 확인한다. `SEARCH "login add"`는 해당 연속 구문이 없으므로 0개를 반환한다.

**30초 발표 답변:** 저장 시점에 작성자와 메시지 단어를 색인하기 때문에 검색할 때 전체 커밋을 읽지 않아도 됩니다. 반복 단어의 중복 등록을 줄이고 원래 단어 순서를 유지해 구문 검색도 지원합니다.

## B5-2-E10

**공식 질의:** `LOG`, `PATH`, `ANCESTORS`에서 사용하는 그래프 탐색 로직을 어떻게 재사용 가능하게 구성했는지 설명할 수 있는가?

**핵심 답변**

세 명령은 동일한 커밋 맵을 쓰며 LOG와 PATH는 역방향 자식 인덱스를 공유한다.

**학습:** 5·6·7장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R06 / B5-2-T06; B5-2-R08 / B5-2-T08; B5-2-R09 / B5-2-T09

[answers](answers.md#b5-2-e10) · [explanations](explanations.md#b5-2-e10) · [evidence](evidence.md#b5-2-e10) · [reproduction](reproduction.md#b5-2-e10) · [expert-qa](expert-qa.md#b5-2-e10)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

**쉽게 이해하기:** 세 명령이 서로 다른 커밋 목록을 따로 저장할 필요가 없다. 동일한 커밋 사전과 부모 관계를 여러 탐색 함수에서 활용한다.

```mermaid
flowchart TD
  R["Repository.commits: 읽기 전용 커밋 사전"] --> L["parent_first: LOG"]
  R --> P["shortest_path: PATH"]
  R --> A["ancestors: ANCESTORS"]
  L --> C["child_index: 자식 목록 생성"]
  P --> C
```

[graph.py](../../src/mini_git/graph.py)의 공통 함수:

```python
def child_index(nodes):
    children = {commit_hash: [] for commit_hash in nodes}
    for commit_hash, node in nodes.items():
        for parent in node.parents:
            children[parent].append(commit_hash)
    return children
```

현재 커밋은 부모 ID만 저장하므로 부모→자식 관계가 필요할 때 이 함수로 자식 목록을 만든다. LOG와 PATH는 이 생성 로직을 공유하지만 각 호출 시 필요한 색인을 다시 만든다. ANCESTORS는 부모 링크만 사용한다.

| 함수 | 역할 |
|---|---|
| `parent_first()` | 부모를 먼저 출력 |
| `shortest_path()` | 최소 간선 경로 |
| `ancestors()` | 모든 조상의 ID |

**직접 확인:** `cli.py`의 LOG, PATH, ANCESTORS 분기에서 graph.py의 함수를 호출하는 위치를 찾는다.

**30초 발표 답변:** 명령 파서와 그래프 알고리즘을 분리하고 공통 커밋 사전을 전달합니다. LOG와 PATH는 child_index를 재사용하며, 조상 탐색은 부모 링크만 이용합니다. 중복 구현을 줄이고 각 알고리즘을 별도로 시험할 수 있습니다.

## B5-2-E11

**공식 질의:** 주요 함수/클래스에 docstring/주석을 어떤 기준으로 작성했는지 설명할 수 있는가?

**핵심 답변**

문서 문자열에는 함수 계약을 적고, 필요한 곳에 알고리즘의 선택 이유를 주석으로 남겼다.

**학습:** 2·3·13장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R11 / B5-2-T11

[answers](answers.md#b5-2-e11) · [explanations](explanations.md#b5-2-e11) · [evidence](evidence.md#b5-2-e11) · [reproduction](reproduction.md#b5-2-e11) · [expert-qa](expert-qa.md#b5-2-e11)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

**핵심:** 문서 문자열(Docstring)은 함수가 무엇을 하는지 설명하고 주석(Comment)은 왜 그렇게 구현했는지 설명한다.

```python
def get(self, commit_hash: str) -> Commit:
    """ID로 커밋을 조회한다. 없으면 KeyError가 발생한다."""
    return self._commits[commit_hash]
```

- 함수 계약: 어떤 값을 입력하고 어떤 값을 반환하는지, 오류 조건은 무엇인지 설명한다.
- 자료형 표시(Type Hint): 입력은 문자열(str), 반환은 Commit이라는 것을 나타낸다.
- 알고리즘 주석: 값이 같을 때 왼쪽부터 선택하면 안정 정렬이 된다는 이유 등 단순히 코드를 반복하지 않는 정보를 남긴다.

예: [sorting.py](../../src/mini_git/sorting.py)의 `merge_sort()` 문서 문자열은 안정성, 평균·최악 시간복잡도, 보조 공간, 원본을 변경하지 않는다는 동작을 설명한다.

**직접 확인:** `Repository`, `Commit`, `MiniGit` 및 `parent_first()`, `shortest_path()`의 Docstring을 열고 각각 한 문장으로 목적을 설명한다.

**30초 발표 답변:** 주요 클래스와 함수에는 책임, 입력과 출력 및 예외를 문서 문자열로 명시했습니다. 코드에서 바로 알기 어려운 알고리즘 선택 이유나 동률 처리 원칙은 주석으로 작성했습니다.

## B5-2-E12

**공식 질의:** 커밋 그래프가 왜 DAG여야 하는지, 사이클이 생기면 어떤 문제가 발생하는지 설명할 수 있는가?

**핵심 답변**

자식은 이미 저장된 부모만 가리키므로 부모로 갈 때마다 생성 순서가 앞서고 사이클이 생길 수 없다.

**학습:** 3·5장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R02 / B5-2-T02

[answers](answers.md#b5-2-e12) · [explanations](explanations.md#b5-2-e12) · [evidence](evidence.md#b5-2-e12) · [reproduction](reproduction.md#b5-2-e12) · [expert-qa](expert-qa.md#b5-2-e12)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

**중요:** 방향성 비순환 그래프(Directed Acyclic Graph, DAG)는 간선에 방향이 있고, 그 방향으로 이동했을 때 출발점으로 되돌아오는 순환이 없는 그래프이다.

```mermaid
flowchart LR
  subgraph G["정상 DAG: 과거 커밋을 참조"]
    C["C"] --> B["B"]
    B --> A["A"]
  end
  subgraph X["잘못된 사이클"]
    X1["A"] --> X2["B"]
    X2 --> X3["C"]
    X3 --> X1
  end
```

왜 DAG여야 하는가?

- 새 커밋이 이미 존재하는 부모를 가리키는 관계는 작업 이력의 선후 조건이다.
- A가 B의 부모이고 B가 다시 A의 부모라면 서로 먼저 만들어져야 한다는 모순이 생긴다.
- 위상 정렬은 순환이 존재할 경우 전체 출력을 완료할 수 없다.
- 방문 집합 없는 탐색은 무한 반복할 수 있다. 현재 조상 탐색의 방문 집합은 반복을 막지만 잘못된 이력 자체를 정당화하는 것은 아니다.

[repository.py](../../src/mini_git/repository.py)의 `add_commit()`:

```python
for parent in parent_ids:
    if parent not in self._commits:
        raise ValueError('unknown parent: ' + parent)
```

커밋 객체는 불변이며, 부모는 새 노드보다 먼저 존재해야 한다. 따라서 정상 API를 통한 커밋 추가에서 순환이 생기지 않는다. [graph.py](../../src/mini_git/graph.py)의 위상 정렬은 방어적으로 결과 개수를 확인한다.

```python
if len(result) != len(nodes):
    raise ValueError('cycle detected')
```

**직접 확인:** [순환 방어 및 잘못된 부모의 자동 시험](reproduction.md#b5-2-e12)을 사용한다. CLI에서 임의 부모 연결을 만들 수 없으므로 그래프 내부 API 수준의 시험이다.

**30초 발표 답변:** 커밋은 과거의 커밋만 부모로 참조하는 이력이므로 DAG여야 합니다. 순환이 발생하면 선후 순서가 모순되어 위상 정렬이 불가능합니다. 현재는 기존 부모만 허용하고 커밋 객체를 불변으로 하여 예방하며 LOG에서도 사이클을 감지합니다.

## B5-2-E13

**공식 질의:** `LOG`에서 “부모가 먼저” 조건을 만족시키기 위해 어떤 접근(예: 위상 정렬 성격의 출력)을 적용했는지 설명할 수 있는가?

**핵심 답변**

위상 정렬에서 남은 부모가 0개인 커밋만 출력 대기열로 옮긴다.

**학습:** 5장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R06 / B5-2-T06

[answers](answers.md#b5-2-e13) · [explanations](explanations.md#b5-2-e13) · [evidence](evidence.md#b5-2-e13) · [reproduction](reproduction.md#b5-2-e13) · [expert-qa](expert-qa.md#b5-2-e13)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

위상 정렬(Topological Sort)은 선행 작업을 먼저 처리하는 정렬이다. 현재 코드의 칸 알고리즘(Kahn's Algorithm)은 남은 부모 수를 이용한다.

설명용 예시: A의 자식이 B와 C이고, D는 B·C 두 부모를 가진다. 여러 부모는 저장소 내부 API로 표현할 수 있지만 CLI MERGE 기능은 현재 범위 밖이다.

```mermaid
flowchart TD
  A["A: 부모 0"] --> B["B: 부모 1"]
  A --> C["C: 부모 1"]
  B --> D["D: 부모 2"]
  C --> D
```

화살표는 출력 선후 관계(부모→자식)를 나타낸다.

| 단계 | 출력 결과 | 남은 부모 수 A/B/C/D | 다음 대기열 |
|---|---|---|---|
| 시작 | 없음 | 0/1/1/2 | A |
| 1 | A | 0/0/0/2 | B, C |
| 2 | A, B | 0/0/0/1 | C |
| 3 | A, B, C | 0/0/0/0 | D |
| 4 | A, B, C, D | 0/0/0/0 | 없음 |

[graph.py](../../src/mini_git/graph.py)의 `parent_first()` 주요 흐름:

```python
remaining = {commit_hash: len(node.parents) for commit_hash, node in nodes.items()}
children = child_index(nodes)
queue = [commit_hash for commit_hash, count in remaining.items() if count == 0]
result = []
for commit_hash in queue:
    result.append(nodes[commit_hash])
    for child in children[commit_hash]:
        remaining[child] -= 1
        if remaining[child] == 0:
            queue.append(child)
```

V는 커밋 수, E는 간선 수이다. 각 커밋과 연결을 처리하므로 시간복잡도는 O(V+E), 추가 공간은 자식 색인과 대기열 등을 포함해 O(V+E)이다.

**직접 실습:** 공통 그래프에서 LOG 결과를 보고 위 표처럼 각 노드의 부모가 앞선 위치에 있는지 직접 확인한다. 다중 부모 검증은 [자동 시험](reproduction.md#b5-2-e13)을 확인한다.

**30초 발표 답변:** 각 커밋에 출력되지 않은 부모 수를 기록합니다. 0인 커밋을 출력하면 자식의 남은 부모 수를 하나씩 줄입니다. 0이 된 자식만 대기열에 넣기 때문에 모든 부모가 먼저 출력됩니다.

## B5-2-E14

**공식 질의:** `PATH`에서 최단 경로를 찾기 위해 어떤 알고리즘(예: BFS)을 선택했고, 간선을 무방향으로 정의한 이유를 설명할 수 있는가?

**핵심 답변**

모든 간선의 비용이 1이므로 BFS 단계가 최소 간선 수다. 부모와 자식으로 모두 이동해 분기 사이 경로를 찾는다.

**학습:** 6장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R08 / B5-2-T08

[answers](answers.md#b5-2-e14) · [explanations](explanations.md#b5-2-e14) · [evidence](evidence.md#b5-2-e14) · [reproduction](reproduction.md#b5-2-e14) · [expert-qa](expert-qa.md#b5-2-e14)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

**너비 우선 탐색(BFS)**은 가까운 거리부터 한 단계씩 방문하는 방법이다. **깊이 우선 탐색(DFS)**은 한 경로를 깊게 방문한 뒤 되돌아온다.

```mermaid
flowchart TD
  A["거리 0: A"] --- B["거리 1: B"]
  A --- C["거리 1: C"]
  B --- D["거리 2: D"]
  B --- E["거리 2: E"]
  C --- F["거리 2: F"]
```

| 구분 | BFS | DFS |
|---|---|---|
| 탐색 기준 | 가까운 노드부터 | 한 방향으로 깊게 |
| 주요 구조 | 대기열(Queue) | 스택(Stack) |
| 동일한 간선 비용의 최단 경로 | 보장 | 일반적으로 보장하지 않음 |
| 현재 활용 | PATH | ANCESTORS |

[graph.py](../../src/mini_git/graph.py)의 실제 구현은 도착점부터 거리 계산을 시작한다.

```python
distance = {end: 0}
queue = [end]
for current in queue:
    if current == start:
        break
    for neighbor in neighbors(nodes, children, current):
        if neighbor not in distance:
            distance[neighbor] = distance[current] + 1
            queue.append(neighbor)
```

`neighbors()`는 부모와 자식 모두를 이웃으로 내보낸다. 이후 출발점에서 거리 값이 하나씩 감소하는 이웃을 고르면 최단 경로가 된다. 동률은 경로 문자열 사전순이다. 자식 색인 구축과 그래프 탐색은 O(V+E)이며 문자열 비교·경로 결과 생성 비용은 별도 고려한다.

**직접 실습:** `PATH c000002 c000003`의 간선 수가 2인 이유를 직접 그려본다. `PATH c000003 c000002`도 반대 방향 경로를 찾을 수 있다.

**30초 발표 답변:** 모든 연결의 이동 비용이 1이므로 BFS의 단계가 최단 거리를 뜻합니다. 부모와 자식을 모두 이웃으로 사용해야 다른 브랜치의 형제 커밋 사이도 탐색할 수 있습니다. 지금 구현은 도착점까지의 거리를 먼저 계산하고 거리 감소 방향으로 경로를 복원합니다.

## B5-2-E15

**공식 질의:** 정렬 알고리즘의 평균/최악 시간복잡도와 안정 정렬 여부를 설명할 수 있는가?

**핵심 답변**

직접 작성한 병합 정렬은 평균·최악 O(n log n)이고 안정적이다.

**학습:** 9·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R04 / B5-2-T04; B5-2-R07 / B5-2-T07

[answers](answers.md#b5-2-e15) · [explanations](explanations.md#b5-2-e15) · [evidence](evidence.md#b5-2-e15) · [reproduction](reproduction.md#b5-2-e15) · [expert-qa](expert-qa.md#b5-2-e15)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

병합 정렬(Merge Sort)은 큰 목록을 작은 목록으로 나눈 다음 정렬하면서 다시 합치는 방식이다.

```text
              [8, 3, 5, 1]
                /        \
            [8, 3]      [5, 1]
             /  \        /  \
           [8]  [3]    [5]  [1]
             \  /        \  /
            [3, 8]      [1, 5]
                \        /
              [1, 3, 5, 8]
```

[sorting.py](../../src/mini_git/sorting.py)의 핵심 코드:

```python
middle = len(items) // 2
left = merge_sort(items[:middle], key)
right = merge_sort(items[middle:], key)
# 병합 중 같은 비교값이면 왼쪽을 먼저 선택
if key(left[i]) <= key(right[j]):
    result.append(left[i])
    i += 1
else:
    result.append(right[j])
    j += 1
```

| 특성 | 값 | 쉽게 이해하기 |
|---|---|---|
| 평균 시간 | O(n log n) | 절반씩 나누고 각 단계에서 전체를 비교 |
| 최악 시간 | O(n log n) | 입력이 뒤섞여도 같은 차수 |
| 보조 공간 | O(n) | 새 목록·병합 공간 필요 |
| 안정 정렬 | 예 | 비교값이 같으면 기존 순서 유지 |

안정 정렬(Stable Sort)의 예: Alice-커밋1, Bob-커밋2, Alice-커밋3을 작성자로 정렬하면 Alice-커밋1, Alice-커밋3, Bob-커밋2가 된다. 좌우의 키가 같을 때 왼쪽이 먼저 선택되므로 원래 순서가 유지된다.

**직접 실습:** `LOG --sort-by=date` 및 `LOG --sort-by=author`를 실행한다. 서로 다른 작성자와 동률을 사용한 [정렬 시험](reproduction.md#b5-2-e15)으로 안정성을 확인한다. 기본 API sorted()/list.sort()는 미션 금지 조건이다.

**30초 발표 답변:** 병합 정렬을 직접 구현했습니다. 데이터를 절반씩 나누고 정렬된 부분을 병합하므로 평균·최악 O(n log n)이며, 동률일 때 왼쪽부터 선택하므로 안정 정렬입니다. 원본 목록은 바꾸지 않습니다.

## B5-2-E16

**공식 질의:** 역색인이 순회 검색보다 빠른 이유를, 자료구조/시간복잡도 관점에서 설명할 수 있는가?

**핵심 답변**

사전에서 곧바로 색인 후보를 얻으며, 단일 토큰의 조회·결과 조립은 평균 O(1+k)이다.

**학습:** 8·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R03 / B5-2-T03; B5-2-R10 / B5-2-T10

[answers](answers.md#b5-2-e16) · [explanations](explanations.md#b5-2-e16) · [evidence](evidence.md#b5-2-e16) · [reproduction](reproduction.md#b5-2-e16) · [expert-qa](expert-qa.md#b5-2-e16)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

**비유:** 천 권의 책을 한 권씩 확인하는 대신 찾아보기에서 해당 단어가 있는 페이지를 바로 찾는 방법이다.

```mermaid
flowchart LR
  Q["검색어 login"] --> S["전체 순회: 모든 커밋 확인"]
  Q --> I["역색인: login 키 조회"]
  I --> R["해당 ID 목록만 가져오기"]
```

| 방식 | 시간복잡도 | 설명 |
|---|---|---|
| 전체 순회 | O(n) | 메시지 길이가 일정하다고 가정할 때 모든 n개를 검사 |
| 단일 단어 역색인 | 평균 O(1+k) | 키 조회 후 k개 결과 조립 |

k는 일치한 커밋 개수이다. 예를 들어 1,000개 중 3개가 일치하면 전체 순회는 1,000개를 검사하지만 역색인은 해당 키와 3개 결과를 중심으로 조회한다. 이는 작업량을 단순화한 이론 예시이지 실제 실행 시간 또는 정확한 연산 횟수는 아니다. 여러 단어의 구문 검색에는 후보 집합의 교집합과 연속 단어 비교 비용이 더해진다.

[search_index.py](../../src/mini_git/search_index.py)의 `keyword_ids()`는 작은 후보부터 확인하고, 단일 단어일 때 후보 ID를 직접 반환한다.

**장점:** 검색 결과가 적을수록 빠른 후보 조회. **단점:** 추가 메모리, 커밋 등록 시 색인 갱신 비용, 많은 결과가 일치하면 이점 감소.

**직접 실습:** `SEARCH login`과 `SEARCH add`를 비교하고 결과 개수에 따라 반환 비용이 달라짐을 생각한다. 기존 [실측](../progress.md#검색-및-10배-입력-실측)을 참조한다.

**30초 발표 답변:** 전체 순회는 모든 메시지를 확인하지만 역색인은 검색어를 키로 후보 ID를 바로 얻습니다. 단일 단어는 평균 O(1+k)이므로 일치 결과가 적을수록 유리합니다. 색인 유지 비용과 메모리 사용량이 추가되는 것은 단점입니다.

## B5-2-E17

**공식 질의:** 커밋 수가 10배 늘어났을 때 병목이 될 지점을 예측하고, 개선 방향(자료구조/알고리즘)을 설명할 수 있는가?

**핵심 답변**

100개에서 1,000개로 늘리자 전체 로그·PATH·날짜 정렬의 측정 시간이 증가했다.

**학습:** 3·6·8·9·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R02 / B5-2-T02; B5-2-R03 / B5-2-T03; B5-2-R04 / B5-2-T04; B5-2-R08 / B5-2-T08

[answers](answers.md#b5-2-e17) · [explanations](explanations.md#b5-2-e17) · [evidence](evidence.md#b5-2-e17) · [reproduction](reproduction.md#b5-2-e17) · [expert-qa](expert-qa.md#b5-2-e17)

**상태**

로컬 근거 VERIFIED. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습

**중요:** 병목(Bottleneck)은 전체 처리 속도를 느리게 만드는 구간이다. 데이터가 많아지면 전체 데이터를 매번 탐색·정렬하는 기능은 부담이 커진다.

[기존 100→1,000개 선형 그래프 실측](../progress.md#검색-및-10배-입력-실측):

| 기능 | 100개 (ms) | 1,000개 (ms) | 해석 |
|---|---:|---:|---|
| 역색인 조회 | 0.001 | 0.001 | 검색 결과 1건, 표시 정밀도 내 동일 |
| 전체 순회 | 0.012 | 0.123 | 약 10배 |
| 기본 LOG | 0.166 | 1.732 | 약 10배 |
| 양 끝 PATH | 0.185 | 1.723 | 그래프 탐색 비용 증가 |
| 날짜 정렬 LOG | 0.260 | 2.834 | 전체 정렬·결과 생성 비용 증가 |

9회 중앙값이며 터미널 출력 시간은 제외된다. 입력 그래프의 형태와 검색 결과 수에 따라 성능은 달라진다. 메모리 사용량은 이 시험에서 측정하지 않았다. 새 시험이 아니라 기존 기록이다. [분기·합류 그래프 100/1,000/10,000개 시험](../evidence/final-preparation.md#분기합류-성능)도 비교할 수 있다.

| 병목 지점 | 이유 | 향후 개선 방향(미구현 제안) |
|---|---|---|
| LOG | 전체 커밋과 간선을 처리 | 필요한 범위만 조회·페이지 단위 출력 |
| PATH | 매 호출 자식 색인 구축과 BFS | 자식 색인 유지, 반복 결과 캐시 |
| ANCESTORS | 도달 가능한 부모를 모두 탐색 | 반복 요청 결과 캐시 |
| 날짜·작성자 정렬 | O(n log n) 전체 정렬 | 정렬용 색인, 정렬 결과 캐시 |
| 메모리 | 커밋·색인 누적 | 저장 구조 최적화·영속 저장소 검토 |

캐시(Cache)는 이미 계산한 결과를 저장해 재사용하는 방법이다. 구조를 바꿀 경우 새 커밋 추가·초기화 시 캐시나 색인을 갱신해야 한다.

**직접 실습:** [성능 기록](../progress.md#검색-및-10배-입력-실측)의 재현 명령을 저장소 루트에서 실행하고, 동일한 데이터 형태·검색 결과·측정 방법으로 비교한다.

**30초 발표 답변:** 커밋이 10배 증가할 때 전체 그래프 탐색과 전체 정렬의 비용이 증가합니다. 실제 기존 시험에서도 LOG·PATH·정렬의 실행 시간이 증가했습니다. 특히 자식 색인을 반복 구축하는 부분과 전체 로그 조립 비용을 줄일 수 있는 개선 방법을 검토하겠습니다.

## B5-2-E18

**공식 질의:** `PATH`의 간선 정의를 “부모 방향만 허용”으로 바꾸면 결과가 어떻게 달라지고, 구현은 무엇을 바꿔야 하는지 설명할 수 있는가?

**핵심 답변**

부모 방향만 허용하면 두 형제 사이의 L→P→R 경로에서 P→R 단계가 사라진다.

**학습:** 6·7장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R08 / B5-2-T08

[answers](answers.md#b5-2-e18) · [explanations](explanations.md#b5-2-e18) · [evidence](evidence.md#b5-2-e18) · [reproduction](reproduction.md#b5-2-e18) · [expert-qa](expert-qa.md#b5-2-e18)

**상태**

현재 기능의 로컬 근거 VERIFIED. 조건 변경 답변은 REFERENCE. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습 — 확장 질문

현재와 조건 변경을 비교한다.

```mermaid
flowchart LR
  subgraph C["현재: 양방향"]
    L["B"] --- P["A"]
    P --- R["C"]
  end
  subgraph N["변경: 부모 방향만"]
    L2["B"] --> P2["A"]
    R2["C"] --> P2
  end
```

| 탐색 | 현재 양방향 | 부모 방향만 허용 |
|---|---|---|
| B에서 C | B→A→C | No path |
| B에서 A | B→A | B→A |
| A에서 B | A→B | No path |

현재 [graph.py](../../src/mini_git/graph.py)의 이웃 함수는 부모·자식 둘 다 반환한다.

```python
yield from nodes[commit_hash].parents
yield from children[commit_hash]
```

부모 방향만 허용하는 새 알고리즘이라면 출발점에서 부모 목록만 따라가는 BFS로 구성할 수 있다. 현재처럼 도착점부터 거리를 계산하는 구조라면 탐색에는 역방향 자식 연결, 경로 복원에는 허용된 부모 연결을 사용하도록 함께 설계해야 한다. 단순히 이웃 함수에서 자식 한 줄을 지우는 것만으로는 현재 역방향 BFS를 안전하게 변환할 수 없다.

**직접 확인:** 현재 제품의 `PATH c000002 c000003`과 `ANCESTORS c000002`을 비교한다. 조건 변경 자체는 실제 적용하지 않고 설명만 한다.

**30초 발표 답변:** 부모 방향만 허용하면 공통 부모에서 형제 커밋으로 내려갈 수 없어 형제 간 경로는 사라집니다. 방향성이 달라지므로 BFS의 이동 방향과 경로 복원 방향을 함께 변경해야 합니다.

## B5-2-E19

**공식 질의:** `LOG --sort-by=author` 요구사항이 “부모-자식 선후도 유지”로 강화된다면, 어떤 전략으로 해결할지 설명할 수 있는가?

**핵심 답변**

사용 가능한 커밋 중 작성자 이름이 가장 앞서는 것을 선택하는 위상 정렬을 쓸 수 있다.

**학습:** 5·9장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R04 / B5-2-T04; B5-2-R06 / B5-2-T06; B5-2-R07 / B5-2-T07

[answers](answers.md#b5-2-e19) · [explanations](explanations.md#b5-2-e19) · [evidence](evidence.md#b5-2-e19) · [reproduction](reproduction.md#b5-2-e19) · [expert-qa](expert-qa.md#b5-2-e19)

**상태**

현재 기능의 로컬 근거 VERIFIED. 조건 변경 답변은 REFERENCE. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습 — 확장 질문

작성자 이름만 기준으로 정렬하면 부모 우선이 깨질 수 있다.

```mermaid
flowchart LR
  P["부모: Zara"] --> C["자식: Alice"]
```

- 작성자 이름만 정렬: Alice → Zara (선후 조건 위반).
- 부모 우선: Zara → Alice (전체 이름순과 충돌할 수 있음).

**해결 전략:** 우선순위 위상 정렬(Priority Topological Sort).

1. 남은 부모 수가 0인 모든 커밋을 후보 대기열에 넣는다.
2. 후보 중 작성자 이름이 가장 앞선 것을 선택한다.
3. 선택한 커밋을 출력하고 자식의 남은 부모 수를 감소시킨다.
4. 0이 된 자식을 후보에 추가하며 반복한다.
5. 동률 처리 기준도 명시한다(예: 등록 순서). 순환 발생 여부를 확인한다.

후보를 우선순위 대기열(Priority Queue)로 관리하는 것이 가능한 설계다. 이는 부모 우선의 제약 안에서 작성자 이름을 우선하는 방식이며, 제약이 충돌할 때 전체 목록의 순수 작성자 오름차순을 보장할 수는 없다.

**직접 확인:** [작성자-부모 선후 충돌 시험](reproduction.md#b5-2-e19)을 읽는다. 현재는 기본 LOG와 옵션 LOG가 별도 조건을 만족한다. 위 확장 전략을 실제 구현한 것이 아니다.

**30초 발표 답변:** 부모 선후 조건을 먼저 지키고, 남은 부모가 없어서 현재 출력 가능한 후보 중 작성자 이름이 가장 앞선 커밋을 선택하겠습니다. 이렇게 하면 위상 정렬의 정확성을 유지하면서 가능한 범위에서 작성자 정렬을 우선할 수 있습니다.

## B5-2-E20

**공식 질의:** 해시 생성 방식을 카운터 기반 ↔ 난수 기반으로 바꿀 때 테스트/재현성/디버깅에 미치는 영향을 설명할 수 있는가?

**핵심 답변**

카운터는 명령 순서가 같으면 ID가 재현된다. 난수 방식은 충돌 검사와 시험용 결정적 생성기가 필요하다.

**학습:** 3·11장 ([목차](../../README.md#13-장별-따라하기)) · B5-2-R02 / B5-2-T02

[answers](answers.md#b5-2-e20) · [explanations](explanations.md#b5-2-e20) · [evidence](evidence.md#b5-2-e20) · [reproduction](reproduction.md#b5-2-e20) · [expert-qa](expert-qa.md#b5-2-e20)

**상태**

현재 기능의 로컬 근거 VERIFIED. 조건 변경 답변은 REFERENCE. 학습자 직접 수행 NOT_VERIFIED.

### 입문자 설명과 실습 — 확장 질문

**비유:** 카운터는 도서관 관리 번호처럼 순서대로 발급하고, 난수 방식은 무작위 추첨처럼 번호를 생성하는 방식이다.

| 비교 | 카운터 기반(현재) | 난수 기반(가정) |
|---|---|---|
| 예시 | c000001, c000002 | a83f29, b39d14 (예시) |
| 재현성 | 같은 새 세션·명령 순서에서 ID 재현 | 별도 제어 없이는 재현 어려움 |
| 디버깅 | 생성 순서 확인 용이 | 실제 생성 ID 확인 필요 |
| 자동 시험 | 고정 ID 기대값 사용 가능 | 반환된 ID를 기반으로 검사하거나 생성기 제어 |
| 중복 방지 | 카운터와 기존 ID 검사 | 생성 후 충돌 검사, 재시도 정책 필요 |

[repository.py](../../src/mini_git/repository.py)의 `_next_hash()`:

```python
self._counter += 1
candidate = f'c{self._counter:06d}'
```

같은 새 프로세스에서 같은 순서로 커밋을 생성하면 동일 ID가 나온다. 같은 프로세스에서 INIT을 다시 수행하면 카운터가 유지되며, 시각은 실제 시간값이므로 전체 커밋 내용이 동일하다는 뜻이 아니다.

난수 기반으로 바꿀 경우 다음 시험 전략을 제안한다.

- 시험에서 고정 ID를 반환하는 결정적 생성기를 주입한다.
- 실제 실행에서는 나온 ID를 이후 PATH 또는 ANCESTORS의 입력으로 사용한다.
- 충돌을 의도적으로 만들어 중복 후보를 다시 생성하는지 확인한다.
- 난수 생성기나 식별자 정책을 실제 테스트와 분리한다.

**직접 실습:** 새 프로세스에서 INIT과 COMMIT 2회를 실행한 뒤 종료하고 다시 같은 명령을 입력하여 ID가 동일한지 확인한다. 같은 프로세스에서 INIT 후 다시 COMMIT하면 이전과 다른 다음 ID를 사용한다. [관련 자동 시험](reproduction.md#b5-2-e20)을 확인한다.

**30초 발표 답변:** 현재 카운터 방식은 동일한 새 세션의 명령 순서에서 ID가 재현되어 시험과 디버깅이 쉽습니다. 난수 기반으로 바꾸면 충돌을 검사하고 시험용 결정적 생성기를 주입하거나 실제 결과 ID를 활용해야 합니다. 현재 ID는 실제 Git의 콘텐츠 기반 암호학적 해시가 아닙니다.

## 입문자 핵심 복습 및 평가 리허설

| 번호 | 핵심 내용 | 번호 | 핵심 내용 |
|---|---|---|---|
| E01 | 초기화·HEAD | E11 | Docstring·주석 |
| E02 | 브랜치 참조·전환 | E12 | DAG·사이클 방지 |
| E03 | 부모 우선 LOG | E13 | 칸의 위상 정렬 |
| E04 | 최단 경로 | E14 | BFS·무방향 탐색 |
| E05 | 조상 탐색 | E15 | 안정 병합 정렬 |
| E06 | 검색·정렬 기능 | E16 | 역색인 복잡도 |
| E07 | 책임별 자료구조 | E17 | 10배 증가·병목 |
| E08 | ID·해시맵 | E18 | 부모 방향 조건 변경 |
| E09 | 역색인 갱신 | E19 | 우선순위 위상 정렬 |
| E10 | 그래프 로직 재사용 | E20 | ID 재현성 |

- [ ] 새 프로세스에서 INIT부터 브랜치와 커밋을 직접 실행한다.
- [ ] 커밋·브랜치·HEAD의 차이를 내 말로 설명하고 그래프를 직접 그린다.
- [ ] DAG가 필요한 이유와 순환 방지 코드를 설명한다.
- [ ] LOG의 남은 부모 수와 BFS의 거리 계산을 한 단계씩 설명한다.
- [ ] PATH와 ANCESTORS 탐색 방향의 차이를 설명한다.
- [ ] 해시맵의 평균 O(1), ID 중복과 사전 내부 충돌의 차이를 설명한다.
- [ ] 역색인에 단어·작성자별 ID를 등록하는 과정과 장단점을 설명한다.
- [ ] 병합 정렬에서 동률을 어떻게 처리하는지 직접 설명한다.
- [ ] 기존 10배 성능 측정의 조건·병목·개선 아이디어를 설명한다.
- [ ] 조건 변경 문항은 현재 기능과 향후 설계를 구분해 답한다.
- [ ] 소스 파일과 함수 위치를 직접 찾아 코드와 예상 결과를 연결한다.
- [ ] 오류와 단절 상태를 포함한 실습을 직접 수행하고 실제 결과를 기록한다.

### 1분 미션 소개 예시

미션 B5-2는 Git의 변경 이력 관리 원리를 학습하기 위한 Mini Git입니다. 커밋과 브랜치 정보를 사전으로 관리하고 커밋의 부모·자식 관계를 방향성 비순환 그래프로 표현했습니다. 부모 우선 로그는 칸의 위상 정렬, 최단 경로는 너비 우선 탐색, 조상 탐색은 스택과 방문 집합을 사용합니다. 빠른 검색에는 역색인, 날짜와 작성자 정렬에는 직접 구현한 안정 병합 정렬을 적용했습니다. 이를 통해 데이터에 적합한 자료구조와 알고리즘을 선택하고 성능 및 장단점을 설명할 수 있습니다.

### 확인 범위 및 제한

- 기존 공식 평가 E01~E20의 질문, 핵심 답변, 학습 연결, 근거·재현·심화 링크 및 상태를 유지한다.
- 이번 추가 내용은 입문자 학습 및 발표 준비를 위한 문서이다. 도식은 개념 또는 명시된 공통 예제를 시각화한 것이다.
- 제품 소스, 기능, 공식 평가 기준은 변경하지 않는다. 조건 변경 E18~E20은 설계 설명이며 추가 기능 구현이나 공식 평가 통과를 뜻하지 않는다.
- 원본 증거의 VERIFIED와 학습자 직접 실행·설명·공식 채점 NOT_VERIFIED를 구분한다. 직접 실습 결과가 확보될 때 해당 체크리스트에 기록한다.
