# B5-2 제2장. 개발환경과 시스템 설계

> 교안 V1.0 · 공식 미션과 설계 후보를 구분한다. 실제 프로그램은 미구현/미검증 상태이다.

[제1장](./01-mission-and-version-control.md) · [미션 원문](../mission.md) · [학습 목차](../../README.md#13-장별-따라하기) · [제2장 실습](../labs/02-environment-and-system-design.md) · [평가 원문](../evaluation/criteria.md)

## 학습 목표
- Python 3.10 이상 및 격리 가상환경을 확인한다.
- 커밋 저장소·명령 파서·탐색·색인·정렬의 책임을 구분한다.
- 허용 자료형과 금지 라이브러리를 설명하고 독립 시험을 계획한다.

준비: 제1장 개념, Git 저장소, Python 3.10 이상. 설치는 별도 승인 환경에서 수행한다.

## 2.1 Python 3.10 이상 및 실행 환경 확인

공식 미션은 Python 3.10 이상을 요구한다. 설치된 버전과 실제 인터프리터 경로를 확인하고 필요하면 프로젝트 전용 가상환경(venv)을 사용한다. 현재 지원 버전을 사용하되 3.10 호환을 주장하는 경우 해당 버전에서도 검증한다. 기본 CLI 및 알고리즘은 외부 라이브러리 없이 구현하는 설계를 권장한다.

최종 실행 진입점은 예를 들어 main.py 하나이며 README.md와 함께 제공한다. 아직 실제 파일을 구현하지 않았으므로 이 장에서 최종 CLI 실행 성공을 가정하지 않는다.

## 2.2 저장소·명령 파서·탐색/정렬/색인 모듈 설계

| 모듈 후보 | 역할 |
|---|---|
| models.py | hash, message, author, timestamp, parents를 가진 커밋 |
| repository.py | 커밋 저장소, 브랜치 참조, HEAD, 현재 사용자 |
| graph.py | 부모 우선 LOG, 무방향 PATH, 조상 탐색 |
| index.py | 키워드 및 작성자 역색인 |
| sorting.py | 직접 구현 정렬 및 비교 기준 |
| cli.py / main.py | 명령 파싱, 실행, 출력, 종료 |

위 경로는 설계 후보이며 아직 실제 생성된 모듈이 아니다. 커밋 저장소는 hash→노드, 브랜치는 이름→끝 커밋, HEAD는 활성 작업 위치를 관리한다. 새 커밋을 만들면 저장소·브랜치·역색인이 함께 일관되게 변경되어야 한다.

```mermaid
flowchart TD
 A[main과 CLI] --> B[명령 처리 및 Repository]
 B --> C[커밋 DAG 및 브랜치 HEAD]
 B --> D[탐색 모듈]
 B --> E[직접 정렬 모듈]
 B --> F[역색인 모듈]
 C --> D
 C --> F
```

- 기본 LOG: 부모가 자식보다 먼저 출력되는 위상 순서.
- PATH: 부모 관계를 무방향 간선으로 사용, 간선 수 최소, 동률은 전체 hash 경로 문자열 사전순.
- ANCESTORS: 부모 방향으로 도달 가능한 조상을 누락/중복 없이 수집.
- SEARCH: 공백 분리·소문자 정규화 키워드 및 작성자 역색인에서 후보를 구함.
- LOG --sort-by=date/author: 정해진 기준으로 직접 정렬하며 기본 LOG의 부모 우선 제약과 구분한다.

## 2.3 기본 자료형 허용 및 그래프/정렬 라이브러리 제한

미션 5-1과 다르게 Mini Git은 list, dict, set 등 기본 자료형 사용이 가능하다. 문자열, 파일 입출력, 시간 처리도 허용된다. 다만 파일 내용 추적·네트워크는 구현하지 않으며 영속성은 요구하지 않는다.

| 예시 | 미션 5-2 |
|---|---|
| dict로 hash→노드 저장 | 허용 |
| set으로 방문 노드 기록 | 허용 |
| list로 인접 관계 저장 | 허용 |
| 그래프 전용 라이브러리로 BFS/위상 정렬 대체 | 금지 |
| sorted(), list.sort() 등 표준 정렬 API | 금지 |

해시맵 평균 O(1) 조회와 그래프 탐색의 시간복잡도를 구분한다. 인접 리스트 기준 일반 BFS는 O(V+E)이나 사전순 동률 규칙 구현 비용은 별도로 분석해야 한다. 정렬 알고리즘은 후속 장에서 직접 구현하고 평균·최악·안정성을 설명한다.

## 2.4 테스트·주석·docstring 및 문서화 기준

문서 문자열(Docstring)은 함수의 계약을 나타낸다. 구현 이유를 설명하는 주석과 역할이 다르다. 모든 줄을 번역하는 것보다 입력/출력/제약/예외/시간복잡도 및 결정 근거를 적는 것이 중요하다.

테스트는 고정 해시·시각을 활용한 결정적 자료와 실제 생성 방식의 유일성 시험을 구분한다. 그래프 시험은 부모 선후, 연결/단절, 동일 노드, 동률 경로, 조상 중복을 확인한다. 실제 커밋의 해시 값을 추정하지 않는다.

명령 오류 및 파싱 시험에는 원문의 대소문자 허용, 따옴표, 없는 브랜치/커밋, 잘못된 인자 등을 포함한다. README에는 실제 실행 진입점·명령 예·제한사항을 작성한다. 이 장에서는 인터페이스 설계와 학습용 예제만 준비한다.

## 평가 연결

[B5-2-E01](../evaluation/EVALUATION_GUIDE.md#b5-2-e01) · [B5-2-E02](../evaluation/EVALUATION_GUIDE.md#b5-2-e02) · [B5-2-E07](../evaluation/EVALUATION_GUIDE.md#b5-2-e07) · [B5-2-E08](../evaluation/EVALUATION_GUIDE.md#b5-2-e08) · [B5-2-E09](../evaluation/EVALUATION_GUIDE.md#b5-2-e09) · [B5-2-E10](../evaluation/EVALUATION_GUIDE.md#b5-2-e10) · [B5-2-E11](../evaluation/EVALUATION_GUIDE.md#b5-2-e11) · [B5-2-E12](../evaluation/EVALUATION_GUIDE.md#b5-2-e12) · [B5-2-E15](../evaluation/EVALUATION_GUIDE.md#b5-2-e15) · [B5-2-E16](../evaluation/EVALUATION_GUIDE.md#b5-2-e16)

본 장은 설계·기초 준비와 관련된다. 기존 추적표의 구현/검증 장은 유지한다. 필요한 근거: 실제 환경과 버전, 설계도, 소스 및 시험 기록. [추적표](../evaluation/traceability.md). 답변 DRAFTED, 미션 실제 실행 NOT_VERIFIED.

## 이해 확인

### 문제 1. Mini Git에서 dict 사용 가능?

<details><summary>정답 확인</summary>

가능하다. Mini Redis와 달리 기본 자료형이 허용된다.

</details>

### 문제 2. sorted는 사용 가능한가?

<details><summary>정답 확인</summary>

불가하다. 표준 정렬 API를 쓰지 않고 직접 정렬한다.

</details>

### 문제 3. HEAD와 브랜치의 관계는?

<details><summary>정답 확인</summary>

HEAD는 현재 작업 위치를 식별하며 브랜치는 끝 커밋을 참조한다.

</details>

### 문제 4. 왜 모듈 단위 시험을 하는가?

<details><summary>정답 확인</summary>

입력/출력 계약 및 오류 원인을 독립적으로 확인하기 위해서다.

</details>

## 다음 장

제3장. 커밋 노드와 저장소 자료구조. 환경 점검과 자료구조 설계 이해 후 진행한다.
