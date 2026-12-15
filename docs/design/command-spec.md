# 명령줄 인터페이스(CLI) 명세

원문은 [미션](../mission.md)이다. 이 표는 현재 제품의 계약을 요약한다. 명령 이름은 대소문자를 구분하지 않으며 공백 포함 인자는 따옴표로 묶는다. 옵션 문법 자체는 명시된 형식을 사용한다.

| 입력 | 처리 | 출력 또는 상태 변화 |
|---|---|---|
| INIT "Alice Kim" | 저장소 초기화 | main, HEAD, 작성자 설정; 이력 초기화, ID 카운터 유지 |
| BRANCH feature | 현재 끝 복사 | 새 브랜치 생성 |
| SWITCH feature | 브랜치 확인 | HEAD 이동 |
| COMMIT "Add login" | 커밋 생성·색인·끝 갱신 | 브랜치, ID, 메시지 |
| LOG | 부모 우선 탐색 | 커밋 ID·작성자·시간·메시지 |
| LOG --sort-by=date / --sort-by=author | 안정 병합 정렬 | 해당 키의 오름차순 |
| PATH c000001 c000002 | 무방향 최소 간선 및 사전순 동률 | Path: ... 또는 No path |
| ANCESTORS c000002 | 부모 방향 탐색 | 모든 조상의 ID(중복 제외) |
| SEARCH login / SEARCH --author="Alice Kim" | 역색인 조회 | 개수와 커밋 ID·메시지 |
| QUIT 또는 EXIT | 반복 입력 종료 | 프로세스 정상 종료 |

## 예외와 복구

| 상황 | 출력 |
|---|---|
| 따옴표·인자 수·정렬 옵션 오류 | Invalid args |
| 존재하지 않는 브랜치·커밋 | Unknown branch: ... / Unknown commit: ... |
| 중복 브랜치 | Branch already exists: ... |
| 초기화 전 실행 | Repository not initialized |
| 잘못된 명령 | Unknown command: ... |

잘못된 명령 이후에도 정상 입력을 계속 받을 수 있다. 빈 입력은 REPL에서 무시한다. 구체적인 문자열과 상태 보호는 [명령 통합 시험](../../tests/integration/command_cases.py), [실제 프로세스 시험](../../tests/e2e/process_cases.py)에서 검증한다.
