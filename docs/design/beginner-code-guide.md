# 입문자용 핵심 코드 읽기

기존 13장 목차를 변경하지 않는 보충 자료다. 제품 코드를 새로 작성하는 교안이 아니라 현재 구현을 읽는 길잡이다.

## 1. 어디서 시작하는가?

| 순서 | 파일·함수 | 책임 |
|---|---|---|
| 1 | [main.py](../../main.py) | 실행 시작. 호환 진입점 |
| 2 | [cli.py](../../src/mini_git/cli.py) / repl, MiniGit.execute | 명령을 반복 입력하고 인자 검사·실행·출력 |
| 3 | [repository.py](../../src/mini_git/repository.py) / Repository.commit | 현재 브랜치 끝을 부모로 삼고 새 커밋 등록 |
| 4 | [search_index.py](../../src/mini_git/search_index.py) / SearchIndex.add | 키워드·작성자별 커밋 ID 등록 |
| 5 | [graph.py](../../src/mini_git/graph.py) / parent_first, shortest_path, ancestors | 관계 탐색 |
| 6 | [sorting.py](../../src/mini_git/sorting.py) / merge_sort | 날짜·작성자 기준 정렬 |

## 2. 처음 보는 Python 문법

아래 작은 코드는 제품을 대신하는 코드가 아닌 설명용 예시다.

| 문법 | 쉬운 풀이 | 실제 사용 위치 |
|---|---|---|
| list | 순서를 유지하는 목록 | graph.py 대기열, 결과 목록 |
| dict | 키로 값을 찾는 사전 | repository.py 커밋·브랜치 맵 |
| set | 중복을 없애고 포함 여부를 찾는 집합 | ancestors의 seen |
| tuple | 항목을 변경할 수 없는 묶음 | Commit.parents, 검색 결과 ID |
| dataclass(frozen=True) | 필드가 정해진, 생성 후 변경할 수 없는 데이터 객체 | Commit |
| MappingProxyType | 내부 사전의 읽기 전용 보기(변경이 반영되는 보기) | commits, branches |
| 타입 힌트 | 함수가 기대하는 입력과 반환값 설명. 자동 형식 검증은 아님 | add_commit, shortest_path |
| yield from | 여러 값을 하나씩 전달 | neighbors |
| lambda | 이름 없이 비교 기준을 정하는 작은 함수 | SORT_KEYS |
| 리스트 축약 | 반복문으로 새 목록 만들기를 한 줄로 표현 | search_keyword |

예를 들어 검색 ID가 ['c000001', 'c000002']이면 다음 두 표현은 같은 목록을 만든다.

```python
result = []
for commit_hash in ids:
    result.append(repo.get(commit_hash))

result = [repo.get(commit_hash) for commit_hash in ids]
```

`lambda node: node.author`는 다음과 같은 역할이다.

```python
def author_key(node):
    return node.author
```

## 3. 커밋 명령의 데이터 흐름

```mermaid
flowchart TD
    A["COMMIT 명령"] --> B["MiniGit.execute: 입력 검사"]
    B --> C["Repository.commit: 현재 끝 커밋 확인"]
    C --> D["add_commit: 부모와 시간 검증, ID 생성"]
    D --> E["SearchIndex.add: 키워드와 작성자 등록"]
    E --> F["커밋 사전에 새 노드 등록"]
    F --> G["활성 브랜치 끝 갱신"]
    G --> H["CLI 결과 출력"]
```

머메이드(Mermaid) 렌더링이 안 되면 위 순서대로 파일과 함수를 열어 확인한다. 다른 브랜치의 포인터는 변경하지 않는다. 정상 CLI 입력의 흐름이다.

## 4. 그래프를 손으로 따라가기

아래 그래프는 [현재 실행 예제](../../examples/basic.txt)의 처음 세 커밋에 대응한다. 화살표는 **자식에서 부모**로 향한다.

```mermaid
flowchart BT
    F["c000002 · feature 로그인"] --> R["c000001 · 공통 부모"]
    M["c000003 · main 결제"] --> R
```

- 기본 LOG: 부모 c000001이 자식들보다 먼저 나온다.
- PATH: 부모 연결을 양방향으로 보고 c000002 → c000001 → c000003을 찾는다.
- ANCESTORS c000002: 부모 방향만 봐서 c000001을 반환한다.
- `SEARCH "login feature"`: c000002의 메시지에 연속 두 토큰이 있다.
- LOG 옵션: 부모 우선 출력과 별개로 안정 병합 정렬(Merge Sort)을 사용한다.

자동 시험은 [시험 지도](../../tests/README.md), 실제 출력은 [최종 검증](../evidence/final-preparation.md)을 참고한다.
