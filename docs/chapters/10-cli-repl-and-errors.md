# B5-2 제10장. CLI·REPL 및 오류 표준

> 교안 V1.0 · 공식 원문 4.5 및 7.1~7.3. 이전 모듈을 연결한 CLI 시험 8/8 PASS. 최종 통합 인수 및 사용자 재현 NOT_VERIFIED.

[제9장](09-manual-sorting.md) · [미션 원문](../mission.md) · [실습](../labs/10-cli-repl-and-errors.md)

## 학습 목표

- 단일 세션에서 모든 필수 명령을 연결한다.
- 명령 파싱, 인자 오류, 옵션과 종료 처리를 설명한다.
- 정상·실패 후 상태 및 사용자 직접 재현을 준비한다.

## 10.1 mini-git> 반복 입력·파싱·exit/quit

CLI(Command Line Interface, 명령줄 인터페이스)의 REPL(Read-Eval-Print Loop, 읽기·실행·출력·반복)은 한 번 생성한 저장소를 유지하며 명령을 실행한다. MiniGit은 제4장 Commands와 제5~9장 탐색·검색·정렬 모듈을 연결한다. python main.py로 시작하고 exit/quit, EOF, Ctrl+C로 종료한다. 실제 Git 저장소나 파일 변경은 하지 않는다.

```mermaid
flowchart LR
 A[mini-git 입력] --> B[명령 분기]
 B --> C[INIT BRANCH SWITCH COMMIT]
 B --> D[LOG PATH ANCESTORS]
 B --> E[SEARCH 및 정렬 옵션]
 C --> F[동일 Repository]
 D --> F
 E --> F
 F --> G[출력 후 반복]
```

## 10.2 명령어 대소문자·공백·따옴표 처리

shlex.split으로 입력을 나누고 명령 이름만 대문자로 정규화한다. INIT "Alice Kim"과 COMMIT "Add login feature"는 공백 있는 인자 하나를 처리한다. 브랜치명·작성자 이름의 대소문자는 보존한다. 따옴표가 닫히지 않으면 Invalid quoting이며 공백만 있는 줄은 REPL에서 무시한다. 입력은 실제 셸에서 실행하지 않는다.

## 10.3 --author 및 --sort-by 옵션 처리

| 입력 | 처리 |
|---|---|
| INIT/BRANCH/SWITCH/COMMIT | 제4장 저장소 및 역색인 |
| LOG | 제5장 부모 우선 출력 |
| PATH / ANCESTORS | 제6~7장 방향별 탐색 |
| SEARCH login | 제8장 소문자 키워드 역색인 |
| SEARCH --author="Alice Kim" | 제8장 작성자 역색인 |
| LOG --sort-by=date/author | 제9장 안정 병합 정렬 |

SEARCH는 전체 커밋을 순회하지 않고 후보 ID만 조회한다. PATH/ANCESTORS는 부모 맵을 명령별로 구성하므로 실제 통합 비용에 O(V+E) 준비 비용이 추가될 수 있다. 대규모 성능 개선은 별도 측정과 구조 검토가 필요하다.

## 10.4 Invalid args·Unknown branch·Unknown commit 검증

| 오류 | 예제 출력 |
|---|---|
| 잘못된 인자 수 | Wrong number of arguments: COMMIT |
| 존재하지 않는 브랜치 | Unknown branch: no |
| 존재하지 않는 커밋 | Unknown commit: no |
| INIT 전 저장소 명령 | Repository not initialized |
| 옵션 오류 | Invalid sort option |
| 따옴표 오류 | Invalid quoting |

원문은 오류 형식을 특정 Redis 규격처럼 고정하지 않는다. 이 장의 명시적 오류 문구는 예제 선택이다. 내부 잘못된 그래프 등 예상하지 못한 오류를 모두 잡아 숨기지 않는다. INIT은 새 세션 상태로 초기화하며 기존 모의 인덱스도 함께 초기화한다. 전체 기능·성능·최소 Python 3.10 및 사용자 인수는 제11장 범위다.

## 평가 연결

[B5-2-E01](../evaluation/EVALUATION_GUIDE.md#b5-2-e01) · [B5-2-E06](../evaluation/EVALUATION_GUIDE.md#b5-2-e06). [추적표](../evaluation/traceability.md) 원문 유지.

## 이해 확인

1. 왜 하나의 저장소를 유지하는가? — 명령 간 상태를 유지한다.
2. SEARCH와 PATH의 차이는? — 역색인 후보 조회와 그래프 탐색이다.
3. LOG 옵션과 기본 LOG의 차이는? — 정렬 기준과 부모 선후 조건을 구분한다.
4. INIT을 다시 수행하면? — 이 예제의 메모리 저장소와 인덱스를 초기화한다.

## 다음 장

제11장. 통합 실습 및 검증.
