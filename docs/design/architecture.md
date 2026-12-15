# 시스템 및 모듈 설계

```mermaid
flowchart TD
    U[사용자] --> M[main.py: 실행 진입점]
    M --> C[cli.py: MiniGit.execute / repl]
    C --> R[repository.py: Repository / Commit]
    R --> I[search_index.py: SearchIndex]
    C --> G[graph.py: 그래프 탐색]
    C --> S[sorting.py: 병합 정렬]
    R -->|읽기 전용 커밋 맵| G
    R -->|커밋 목록| S
    C -->|결과 또는 오류| U
```

| 경로 | 책임 | 의존 관계 |
|---|---|---|
| [main.py](../../main.py) | 기존 실행 명령·import 호환 | 실제 CLI |
| [cli.py](../../src/mini_git/cli.py) | 입력 파싱·검증·명령 분기·결과 형식 | Repository, graph, sorting |
| [repository.py](../../src/mini_git/repository.py) | Commit·브랜치·HEAD·사용자·조회·커밋 생성 | SearchIndex |
| [graph.py](../../src/mini_git/graph.py) | 자식 색인, 부모 우선 로그, 최단 경로, 조상 | 읽기 전용 맵 |
| [search_index.py](../../src/mini_git/search_index.py) | 단어/작성자 역색인 갱신 및 후보 조회 | 커밋의 정보 |
| [sorting.py](../../src/mini_git/sorting.py) | 비교 기준별 안정 병합 정렬 | 입력 목록과 key 콜백 |

## 명령 실행 흐름

`repl` → `MiniGit.execute` → 명령어 및 인자 검증 → 초기화 확인 → 모듈별 실행 → 결과 문자열 반환 → 터미널 출력. `COMMIT`의 경우 현재 브랜치 끝 조회 → 기존 부모 검증 → ID 및 시각 생성 → 역색인 등록 → 커밋 저장 → 활성 브랜치 끝 이동이다. `LOG` 기본 모드는 그래프에 위상 정렬을 적용하고 옵션 모드는 목록 복사본에 안정 병합 정렬을 적용한다.

## 배치 결정 및 호환성

루트 파일은 기존 실습의 import와 `python main.py`를 유지하는 연결 파일이다. 별도 구현을 복제하지 않는다. `test_mini_git.py`는 기존 명령으로 분류된 시험을 모은다. 원래 `backup/` 자료는 이동하거나 삭제하지 않으며 이 이름을 보존 자료 구역으로 사용한다. 장별 독립 예제는 기존 임시 폴더 실습을 유지하고 제품 구현과 구분한다. 시험·설계·발표는 [지식 연결표](knowledge-map.md)에서 찾는다.

내부 브랜치 사전과 HEAD는 저장소 메서드로만 수정하고, 외부에는 읽기 전용 조회를 제공한다. 검색 색인의 조회 결과는 불변 튜플이다. 공개 CLI 명령 및 이전 루트 import의 동작은 유지한다.
