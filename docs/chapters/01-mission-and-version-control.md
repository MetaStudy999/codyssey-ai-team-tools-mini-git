# B5-2 제1장. 미션 이해와 버전 관리 원리

> 교안 V1.0 · 현행 목차 기준 · 보충 기술 설명은 학습용이며 공식 원문을 변경하지 않는다. 실제 프로그램 시험은 미실시.

[미션 원문](../mission.md) · [학습 목차](../../README.md#13-장별-따라하기) · [제1장 실습](../labs/01-mission-and-version-control.md) · [평가 원문](../evaluation/criteria.md)

**학습 목표**
- Git과 Mini Git의 기능 범위 및 필수 제출물을 구분한다.
- 커밋·브랜치·HEAD·해시·메타데이터의 관계를 설명한다.
- 커밋 그래프에서 부모 관계·부모 우선 로그·최단 경로·조상을 구분한다.

준비: 미션 원문, 평가 안내, 저장소 및 기본 터미널 개념. 새 환경 설치는 후속 장에서 수행한다.

## 1.1 Git과 Mini Git의 차이 및 필수 제출물

Git은 분산 버전 관리 시스템이다. 파일 변경 이력을 기록하고 브랜치를 통해 병렬 개발을 지원한다. 이번 미션은 Git의 커밋과 그래프, 검색·정렬 원리를 학습하기 위한 메모리 기반 시뮬레이터를 만들며 공식 학습시간은 80시간이다.

| 항목 | 실제 Git | Mini Git 필수 범위 |
|---|---|---|
| 기록 | 파일 변경 이력 및 커밋 | 커밋 메타데이터와 부모 관계 |
| 저장 | Git 저장소 | 메모리상 동작으로 충분 |
| 협업 | 원격 저장소, 네트워크 | 네트워크 구현하지 않음 |
| 명령 | Git CLI | mini-git> REPL |
| 알고리즘 | 실제 Git 내부 구현 | 탐색·인덱싱·정렬 직접 학습 |

필수 결과물은 CLI 프로그램 1개, 실행 시작 파일(예: main.py) 및 README.md다.

| 구분 | 명령 |
|---|---|
| 초기화·브랜치·커밋 | INIT, BRANCH, SWITCH, COMMIT |
| 로그·탐색 | LOG, PATH, ANCESTORS |
| 검색·정렬 | SEARCH, SEARCH --author, LOG --sort-by |
| 종료 | exit / quit |

명령어 대소문자는 구분하지 않고 공백이 포함된 문자열은 따옴표로 입력한다. Python 3.10 이상이며 그래프 전용 라이브러리, sorted(), list.sort() 등 표준 정렬 API는 금지한다. list/dict/set 등 기본 자료형은 사용할 수 있다. Diff, Merge 및 정렬 성능 비교는 선택 과제다.

## 1.2 커밋·브랜치·HEAD·해시·메타데이터 개념

| 개념 | 쉬운 설명 | 실제 역할 |
|---|---|---|
| 커밋(Commit) | 변경 이력의 한 기록 | hash/message/author/timestamp/parents를 가진 노드 |
| 브랜치(Branch) | 작업 흐름에 붙인 이름표 | 특정 끝 커밋을 가리키는 참조 |
| HEAD | 현재 작업 위치를 알려주는 표시 | 활성 브랜치 또는 현재 커밋 관계 관리 |
| 해시(Hash) | 기록의 식별 번호 | 세션 내 커밋 구별; 유일성 보장 |
| 메타데이터(Metadata) | 기록을 설명하는 정보 | 작성자, 시각, 메시지, 부모 등 |

실제 Git의 객체 식별 방식과 미션의 식별자 생성 규칙은 같을 필요가 없다. Mini Git은 카운터 또는 난수 등을 사용해도 되지만 중복이 없어야 한다. 최초 커밋은 부모가 없으며 새 브랜치는 기존 커밋을 복사하는 것이 아니라 참조를 만든다.

## 1.3 방향성 비순환 그래프(DAG)와 학습 목표

방향성 비순환 그래프(Directed Acyclic Graph, DAG)는 방향이 있고 순환하는 경로가 없는 그래프다. Mini Git에서 자식 커밋은 부모 커밋을 가리킨다.

```mermaid
flowchart BT
 B[B feature] --> A[A 최초 커밋]
 C[C main] --> A
```

위 그림은 가상 식별자를 사용한 교육 예제다.

- 기본 LOG: A가 B와 C보다 먼저 나와야 한다. B와 C의 상대 순서는 원문이 강제하지 않는다.
- PATH B C: 부모 간선을 무방향으로 해석하면 B→A→C가 최단이다.
- ANCESTORS B: 부모 방향으로 A에 도달하므로 A를 반환한다.
- SEARCH: 메시지 토큰 또는 작성자→커밋 목록 역색인(Inverted Index)을 사용한다.
- LOG --sort-by: 날짜 또는 작성자 기준으로 직접 정렬한다. 기본 LOG의 부모 우선 조건과 옵션 정렬을 구분한다.

최단 경로가 여러 개이면 전체 hash 경로 문자열의 사전순 최소를 선택해야 한다. 기본 너비 우선 탐색(Breadth-First Search, BFS)은 무가중치 그래프의 최단 거리 탐색에 적합하지만 동률 선택 규칙은 구현에서 따로 보장해야 한다.

현재는 목표 구조를 이해하는 단계다. 후속 장에서 실제 커밋 구조, 브랜치, 그래프 탐색, 역색인, 정렬 및 CLI를 구현하고 검증한다. 기존 Git의 명령 동작은 원리를 관찰하기 위한 참고이지 Mini Git 구현을 대체하지 않는다.

## 평가와 연결

[B5-2-E01](../evaluation/EVALUATION_GUIDE.md#b5-2-e01) · [B5-2-E02](../evaluation/EVALUATION_GUIDE.md#b5-2-e02) · [B5-2-E03](../evaluation/EVALUATION_GUIDE.md#b5-2-e03) · [B5-2-E04](../evaluation/EVALUATION_GUIDE.md#b5-2-e04) · [B5-2-E05](../evaluation/EVALUATION_GUIDE.md#b5-2-e05) · [B5-2-E07](../evaluation/EVALUATION_GUIDE.md#b5-2-e07) · [B5-2-E08](../evaluation/EVALUATION_GUIDE.md#b5-2-e08) · [B5-2-E12](../evaluation/EVALUATION_GUIDE.md#b5-2-e12) · [B5-2-E13](../evaluation/EVALUATION_GUIDE.md#b5-2-e13) · [B5-2-E14](../evaluation/EVALUATION_GUIDE.md#b5-2-e14)

위 ID는 본 장에서 기초 개념을 준비할 관련 평가 문항이며 기존 추적표의 실제 구현/검증 장은 유지한다. [공식 추적표](../evaluation/traceability.md)에서 시험 조건을 확인한다. 답변은 아직 DRAFTED이고 실제 증거는 NOT_VERIFIED이다.

## 이해 확인 및 핵심 요약

### 문제 1. 브랜치를 생성하면 커밋이 복제되는가?

<details><summary>정답 확인</summary>

아니다. 현재 커밋을 가리키는 새로운 참조를 만든다.

</details>

### 문제 2. 커밋 그래프에서 순환이 생기면 왜 문제인가?

<details><summary>정답 확인</summary>

부모 이력 탐색과 부모 우선 위상 순서의 전제가 깨진다.

</details>

### 문제 3. PATH와 ANCESTORS의 탐색 방향은?

<details><summary>정답 확인</summary>

PATH는 무방향, ANCESTORS는 부모 방향이다.

</details>

### 문제 4. Mini Git에서 sorted()를 사용할 수 있는가?

<details><summary>정답 확인</summary>

표준 정렬 API는 금지된다. 정렬 알고리즘을 직접 구현해야 한다.

</details>

## 다음 장

제2장. 개발환경과 시스템 설계. 먼저 [실습](../labs/01-mission-and-version-control.md)을 직접 실행하고 이해 확인 문제를 자신의 말로 답한다. 이 장의 완료는 본 미션 구현 완료가 아니다.
