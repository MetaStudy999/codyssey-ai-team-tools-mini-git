# 함수 계약 및 코드 위치

| 함수·클래스 | 입력 → 처리 → 반환·예외 |
|---|---|
| [MiniGit.execute](../../src/mini_git/cli.py) | 명령 문자열 → 파싱·입력 검증·명령별 실행 → 결과 문자열/표준 오류 문구 |
| [repl](../../src/mini_git/cli.py) | 선택적 CLI 객체·입출력 함수 → 반복 처리 → 정상 종료 |
| [Repository.reset](../../src/mini_git/repository.py) | 작성자 → 메모리 상태 초기화 → None; ID 카운터 보존 |
| [Repository.get](../../src/mini_git/repository.py) | ID → 사전 조회 → Commit 또는 KeyError |
| [Repository.add_commit](../../src/mini_git/repository.py) | 메시지·부모·시각 → 검증·ID 생성·색인·저장 → Commit; 부모/시간대 오류는 ValueError |
| [Repository.branch / switch](../../src/mini_git/repository.py) | 이름 → 복사 또는 HEAD 이동 → None/ValueError |
| [Repository.commit](../../src/mini_git/repository.py) | 메시지 → 활성 브랜치 끝으로 커밋 추가 → Commit |
| [child_index / parent_first](../../src/mini_git/graph.py) | 커밋 맵 → 자식 링크·부모 우선 탐색 → 맵 또는 커밋 목록; 사이클 감지 |
| [shortest_path](../../src/mini_git/graph.py) | 맵·출발/도착 ID → 무방향 BFS 및 경로 복원 → 문자열/None; 미지 ID KeyError |
| [ancestors](../../src/mini_git/graph.py) | 맵·시작 ID → 부모 방향 스택 탐색 → 중복 없는 조상 ID 목록; 미지 ID KeyError |
| [SearchIndex.add](../../src/mini_git/search_index.py) | Commit → 단어·작성자별 등록 → None |
| [SearchIndex.keyword_ids / author_ids](../../src/mini_git/search_index.py) | 검색어/작성자 → 후보 조회·구문 확인 → 읽기 전용 튜플(tuple[str, ...]) 스냅샷 |
| [Repository.search_keyword / search_author](../../src/mini_git/repository.py) | 검색 문자열 → 색인 ID 조회·커밋 변환 → Commit 목록 |
| [merge_sort](../../src/mini_git/sorting.py) | 목록·key 함수 → 분할·병합 → 새 안정 정렬 목록 |

소스에는 주요 계약을 한글 문서 문자열로 작성한다. 이름은 기존 공개 API를 유지하고, 입력·출력과 불변 조건을 주석에서 설명한다.

## 주요 자료형과 공개 계약

| 공개 함수·속성 | 입력 | 반환 |
|---|---|---|
| Repository.add_commit | message: str, parents: Iterable[str], timestamp: datetime 또는 None | Commit |
| Repository.commits | 읽기 전용 속성 | Mapping[str, Commit] |
| Repository.branches | 읽기 전용 속성 | Mapping[str, str 또는 None] |
| Repository.head | 읽기 전용 속성 | str |
| child_index / parent_first | Mapping[str, Commit] | dict[str, list[str]] / list[Commit] |
| shortest_path / ancestors | 커밋 맵 및 ID 문자열 | str 또는 None / list[str] |
| SearchIndex.keyword_ids / author_ids | str | tuple[str, ...] |
| merge_sort | Sequence[T], Callable[[T], Any] | list[T] |
| repl | 선택 MiniGit 객체, 읽기/쓰기 콜백 | None |

타입 힌트(Type Hint)는 독자와 코드 분석 도구를 위한 자료형 명세다. 입력의 모든 유효성을 런타임에서 검사한다는 뜻은 아니다. T는 입력과 결과의 원소 자료형을 연결하고, 정렬 key 값에는 서로 <= 비교가 가능해야 한다. 외부 패키지를 설치하지 않으며 typing은 표준 라이브러리로만 사용한다.
