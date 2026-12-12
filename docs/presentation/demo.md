# B5-2 Mini Git CLI 시연

시연에는 약 2분 15초를 배정한다. 아래 입력은 Python 3.10.22와 3.12.3의 가상 터미널 통합 시험에서 사용한 가상 데이터다. 발표 현장에서 실행한 결과는 발표자가 직접 확인한다. [검증 환경·입력·실제 출력](../progress.md#단계-07-후속-실제-시험)

## 1. 시작 및 분기

저장소 루트에서 새 Mini Git 프로세스를 연다.

```bash
python3 --version
python3 -B main.py
```

`mini-git>` 프롬프트에서 다음을 입력한다. 같은 프로세스에 이어서 입력해야 아래 커밋 ID를 그대로 사용할 수 있다.

```text
iNiT "김 민지"
BRANCH island
COMMIT "공통 루트"
BRANCH feature
SWITCH feature
COMMIT "로그인 수정"
SWITCH main
COMMIT "결제 수정"
SWITCH island
COMMIT "분리 루트"
```

화면에서 현재 사용자와 `[feature c000002]`, `[main c000003]`, `[island c000004]`를 짚는다. E01·E02의 근거다. [초기화](../evaluation/evidence.md#b5-2-e01) · [분기](../evaluation/evidence.md#b5-2-e02)

## 2. 탐색과 검색

```text
LOG
PATH c000002 c000003
PATH c000001 c000004
ANCESTORS c000002
SEARCH "로그인 수정"
SEARCH --author="김 민지"
```

두 버전 모두 기본 `LOG`의 순서가 `c000001`, `c000004`, `c000002`, `c000003`이었다. 공통 부모는 두 자식보다 앞에 있다. 시연 중 아래 관측점에서 화면을 멈춘다.

| 명령 | 기존 실제 출력에서 확인한 내용 | 평가 근거 |
|---|---|---|
| 두 `PATH` | 공통 부모를 거치는 경로 및 `No path` | [E04](../evaluation/evidence.md#b5-2-e04) |
| `ANCESTORS c000002` | `c000001` 하나 | [E05](../evaluation/evidence.md#b5-2-e05) |
| 두 `SEARCH` | 구문 검색 한 건, 전체 작성자 검색 네 건 | [E06](../evaluation/evidence.md#b5-2-e06) |

## 3. 정렬·오류·복구

```text
LOG --sort-by=date
LOG --sort-by=author
SWITCH missing
PATH c000001 missing
COMMIT "
SWITCH main
COMMIT "오류 후 복구"
ANCESTORS c000005
QUIT
```

기존 터미널 시험에서 두 옵션의 출력 순서는 `c000001`부터 `c000004`까지였다. 작성자가 한 명인 시연에서는 작성자 간의 정렬 기준을 구분할 수 없으므로, 다른 작성자·시간·동률을 사용한 [별도 자동 시험](../evaluation/reproduction.md#b5-2-e06)을 근거로 제시한다. 오류 메시지 세 가지 뒤 `c000005`가 생성되고 조상 `c000003`과 `c000001`이 출력됐다는 점을 보여 준다.

## 대체 화면용 실제 로그

다음은 기존 Python 3.10.22 터미널 실행에서 발췌했다. 시작 상태나 ID가 시연 중 예상과 다르면 해당 결과를 현장 재현 미확인으로 기록하고 이 로그를 제시한다. [원본 실행 기록](../progress.md#단계-07-후속-실제-시험)

```text
Current user: 김 민지
mini-git> [feature c000002] 로그인 수정
mini-git> Path: c000002->c000001->c000003
mini-git> No path
mini-git> c000001
mini-git> Found 1 commits:
c000002: 로그인 수정
mini-git> Found 4 commits:
```

```text
mini-git> Unknown branch: missing
mini-git> Unknown commit: missing
mini-git> Invalid args
mini-git> Switched to branch: main
mini-git> [main c000005] 오류 후 복구
mini-git> c000003
c000001
```
