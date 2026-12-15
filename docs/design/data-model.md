# 커밋 데이터 모델

메모리 자료구조이며 SQL 테이블이 아니다. 한 프로세스가 종료되면 이력은 사라진다. `Commit.hash`는 세션 순번 기반 식별자이지 실제 Git의 내용 해시가 아니다.

```mermaid
flowchart TD
    Repo[Repository] --> Commits[커밋 ID → Commit]
    Repo --> Branches[브랜치명 → 최신 커밋 ID 또는 None]
    Repo --> HEAD[현재 브랜치명]
    Repo --> Author[현재 작성자]
    Repo --> Counter[세션 ID 카운터]
    Repo --> Index[SearchIndex]
    Index --> Words[소문자 토큰 → 커밋 ID와 단어열]
    Index --> Authors[정확한 작성자 → 커밋 ID 목록]
    Commits --> Parent[Commit.parents: 기존 커밋 참조]
    Parent --> Commits
    HEAD --> Branches
```

| 데이터 | 자료형·내용 | 책임 |
|---|---|---|
| Commit.hash | str | 세션 내 고유 ID |
| Commit.message | str | 커밋 메시지 |
| Commit.author | str | 생성 시 작성자 |
| Commit.timestamp | datetime | UTC 시간대의 생성 시각 |
| Commit.parents | tuple[str, ...] | 부모 ID 참조, 0개 이상 |
| Repository._commits | dict | ID 기반 조회 |
| Repository._branches / branches | dict / 읽기 전용 Mapping | 브랜치별 끝 ID, 초기에는 None |
| Repository._head / head | str / 읽기 전용 속성 | 활성 브랜치 이름 |
| Repository.author | str | 다음 커밋의 작성자 |
| Repository._counter | int | 초기화 후에도 이어지는 ID 카운터 |
| SearchIndex._by_author | dict | 작성자와 ID 연결 |
| SearchIndex._by_keyword | dict | 토큰별 ID 및 원문 토큰열 연결 |

## 불변 조건과 보호 범위

- 기존 부모만 참조하므로 정상 추가 경로에서 사이클이 생기지 않는다. 중복/없는 부모는 등록 전 거부한다.
- `Commit`은 frozen 데이터 클래스이며 커밋 맵은 읽기 전용 뷰로 조회한다.
- `branch`는 HEAD를 이동하지 않고, `switch`는 존재하는 브랜치만 허용한다. `commit`은 활성 브랜치의 끝만 이동한다.
- 역색인은 새 커밋에서 갱신되고 INIT 시 커밋과 함께 초기화된다. 조회 결과는 변경 불가능한 튜플(tuple)로 전달하여 내부 색인에 쓰기 접근을 허용하지 않는다.
- `branches` 및 `commits`는 읽기 전용 뷰, `head`는 읽기 전용 속성이다. 브랜치 생성·전환·커밋은 공개 메서드를 사용한다. 정상적인 조회와 `author` 변경은 유지한다.
- 부모와 시간대 오류는 상태 변경 전 검증한다. 밑줄로 시작하는 내부 속성에 대한 고의 접근 또는 프로세스 메모리 장애까지 격리하는 보안 경계·트랜잭션은 아니다. [상태 보호 시험](../../tests/integration/contract_cases.py)
