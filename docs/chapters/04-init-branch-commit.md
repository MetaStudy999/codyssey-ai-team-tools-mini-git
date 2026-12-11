# B5-2 제4장. 초기화·브랜치·커밋 명령 구현

> 교안 V1.0 · 공식 4.5.1~4.5.4 및 4.3. 독립 명령 시험 9/9 PASS. 전체 CLI 및 검색·탐색 미검증.

[제3장](03-commit-node-and-repository.md) · [미션 원문](../mission.md) · [실습](../labs/04-init-branch-commit.md)

## 학습 목표

- INIT으로 빈 main 브랜치, HEAD, 현재 사용자를 설정한다.
- BRANCH와 SWITCH가 노드 복사가 아닌 참조 이동임을 설명한다.
- COMMIT에서 부모와 활성 브랜치 및 두 역색인을 갱신한다.
- 잘못된 입력을 거부하고 기존 상태를 유지한다.

준비: Python 3.10 이상, 제3장 Repository. 실제 Git 저장소가 아닌 메모리 내 시뮬레이터를 구현한다.

## 4.1 INIT 및 main/HEAD/현재 사용자 초기화

초기화(INIT)는 저장소와 역색인을 비우고 현재 사용자 및 main 브랜치를 만든다. 브랜치 끝 커밋이 없는 상태를 None으로 표현하고 HEAD에는 활성 브랜치명 main을 둔다. 이 예제는 새 INIT이 기존 메모리 세션을 초기화하는 계약을 선택했다. 실제 Git 파일은 변경하지 않는다.

명령 파서는 shlex.split으로 따옴표 문자열을 하나의 인자로 처리한다. 명령 이름만 upper로 변환하여 대소문자 구분 없이 해석한다. 잘못된 따옴표와 누락된 인자를 거부한다. 이름·메시지의 대소문자는 보존한다.

## 4.2 BRANCH와 SWITCH의 포인터 이동

BRANCH feature는 현재 커밋을 가리키는 새 참조를 생성하며 현재 HEAD는 유지한다. SWITCH feature는 HEAD의 활성 브랜치명만 바꾼다. 커밋 객체 자체는 복사하지 않는다.

```text
초기 COMMIT 이후: main -> A, HEAD = main
BRANCH feature: main -> A, feature -> A, HEAD = main
SWITCH feature: HEAD = feature, 두 끝 참조는 그대로
```

중복 브랜치 및 없는 브랜치로 전환하는 경우를 거부하며 기존 상태는 유지한다. 아직 커밋 없는 브랜치의 끝은 None으로 표현한다.

## 4.3 COMMIT 생성 및 부모·브랜치·역색인 갱신

```mermaid
flowchart TD
 A[COMMIT message] --> B[현재 사용자와 활성 브랜치]
 B --> C[현재 tip을 부모로 결정]
 C --> D[Repository.add_commit]
 D --> E[활성 브랜치 tip 갱신]
 E --> F[작성자 역색인 갱신]
 E --> G[키워드 역색인 갱신]
 F --> H[결과 출력]
 G --> H
```

최초 커밋은 부모가 없다. 이후 커밋은 현재 HEAD가 가리키는 끝을 부모로 사용한다. 제3장 Repository는 노드를 추가하고 본 장의 명령 계층이 활성 브랜치 참조를 갱신한다.

역색인(Inverted Index)은 작성자 또는 키워드에서 커밋 ID 목록으로 접근하는 구조다. 작성자와 키워드 두 인덱스를 분리한다. 키워드는 공백 분리·소문자 변환 후 중복 토큰을 제거한다. 이 미션에서는 dict/set을 허용하지만 표준 정렬 API는 사용하지 않는다. 검색 명령과 출력 순서는 후속 장에서 구현한다.

## 4.4 초기 커밋·분기·잘못된 브랜치 처리

```text
A(c000001)
|-- B(c000002, feature)
`-- C(c000003, main)
```

위 구조는 feature를 만든 뒤 B를 커밋하고 main으로 돌아와 C를 커밋한 경우다. B와 C 모두 A를 부모로 가진다. 기존 브랜치만 존재하고 다른 브랜치 참조는 변경되지 않는다.

| 시험 | 기대 상태 |
|---|---|
| INIT "Alice Smith" | 사용자 이름 보존, main 및 빈 저장소 |
| COMMIT root | 최초 부모 없음 |
| BRANCH/SWITCH 후 분기 | 독립 tip 및 같은 부모 |
| 반복 키워드 Login login | 같은 커밋 ID 한 번만 색인 |
| 없는 브랜치 | 오류, HEAD 유지 |
| 잘못된 명령·따옴표·인자 | 오류, 커밋 추가 안 함 |
| 다시 INIT | 메모리 상태 및 인덱스 초기화 |

이 장의 결과 문자열은 학습용이며 공식 출력 예시와 구분한다. 초기화 전 명령, 오류 문자열, 종료 및 전체 REPL(읽기·실행·출력 반복)은 후속 통합에서 공식 규칙에 맞춰 검토한다. 일반 정상 상태의 메모리 실행을 대상으로 하며 예외적인 메모리 할당 실패 시 다중 상태의 원자성은 아직 보장하지 않는다.

## 평가 연결

[B5-2-E01](../evaluation/EVALUATION_GUIDE.md#b5-2-e01) · [B5-2-E02](../evaluation/EVALUATION_GUIDE.md#b5-2-e02) · [B5-2-E07](../evaluation/EVALUATION_GUIDE.md#b5-2-e07) · [B5-2-E09](../evaluation/EVALUATION_GUIDE.md#b5-2-e09)

E01/E02는 초기 상태와 분기 시험, E07은 저장소·브랜치·HEAD·사용자 분리, E09는 COMMIT 시 인덱스 갱신을 직접 코드로 설명한다. [추적표](../evaluation/traceability.md)는 유지하며 사용자 직접 재현과 전체 명령은 미검증이다.

## 이해 확인

1. BRANCH가 HEAD를 전환하는가? — 아니다. SWITCH가 전환한다.
2. 최초 커밋 부모는? — 빈 튜플이다.
3. COMMIT은 어느 tip을 변경하는가? — 활성 브랜치의 tip만 변경한다.
4. 키워드가 반복되면? — 한 커밋에 대해 같은 토큰을 한 번 기록한다.
5. LOG/PATH가 구현되었는가? — 아니다. 다음 장부터 구현한다.

## 다음 장

제5장. 그래프 구조와 부모 우선 로그. 9개 시험을 재현하고 분기 그래프를 손으로 그린다.
