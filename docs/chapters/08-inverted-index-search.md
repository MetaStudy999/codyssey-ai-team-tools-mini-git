# B5-2 제8장. 역색인 기반 검색

> 교안 V1.0 · 공식 원문 4.3/4.5.9~10. 제4장 인덱스와 연결한 독립 시험 10/10 PASS. 전체 CLI 미검증.

[제7장](07-ancestor-search.md) · [공식 미션](../mission.md) · [실습](../labs/08-inverted-index-search.md)

## 학습 목표

- 역색인의 키워드 및 작성자 검색 원리를 설명한다.
- 커밋 시 인덱스 갱신과 중복 방지 흐름을 검증한다.
- 후보만 조회하는 SEARCH 명령을 구현하고 전체 순회와 비교한다.

## 8.1 키워드 split/lower 정규화와 작성자 인덱스

역색인(Inverted Index)은 데이터에서 단어를 찾는 대신 단어에서 해당 데이터의 위치를 찾는 구조다. 공식 원문은 메시지를 공백 기준 split하고 lower로 소문자화하도록 요구한다.

| 메시지/작성자 | 인덱스 |
|---|---|
| Login login API / Alice | login→c000001, api→c000001 |
| 작성자 Alice | Alice→c000001 |

제4장 코드의 set으로 동일 메시지의 중복 토큰을 한 번만 등록한다. 문장부호 제거, 부분 문자열 검색, 다중 토큰 AND/OR 검색은 필수 조건이 아니므로 추가하지 않는다. 예제는 정확한 토큰 및 작성자 이름 일치 정책을 선택한다. login, 과 login은 다른 토큰이다.

## 8.2 커밋 시 keyword/author 역색인 갱신

```mermaid
flowchart LR
 A[COMMIT] --> B[노드 생성 및 브랜치 갱신]
 B --> C[작성자 인덱스 추가]
 B --> D[split / lower / 중복 제거]
 D --> E[키워드 인덱스 추가]
 F[SEARCH] --> C
 F --> E
```

제4장의 Commands.execute는 성공한 COMMIT에서만 저장소와 브랜치 끝을 갱신하고 by_author/by_keyword에 ID를 추가한다. INIT으로 새 세션을 만들면 두 인덱스를 비운다. 동일 키워드에 여러 커밋이 있을 경우 ID 목록을 유지한다. 이 장의 search 함수는 이 기존 인덱스를 읽기만 한다. 실제 저장소의 Git 이력과는 별개다.

## 8.3 SEARCH 및 SEARCH --author 구현

| 명령 | 처리 |
|---|---|
| SEARCH LOGIN | 소문자 login 후보 조회 |
| SEARCH --author="Alice Smith" | 작성자 이름 그대로 조회 |
| SEARCH unknown | Found 0 commits |
| SEARCH | 인자 오류 |

shlex.split으로 따옴표를 처리한다. 저장소 미초기화와 빈 작성자도 구분한다. 후보 ID로 Repository.get을 호출하여 메시지를 표시한다. 실제 출력 순서는 인덱스 추가 순서이며 원문이 별도 정렬을 강제하지 않는다. LOG --sort-by는 제9장의 별도 직접 정렬 요구다.

## 8.4 후보 조회와 전체 순회 비교 및 시간복잡도

전체 순회는 커밋 N개 각각의 메시지를 읽고 토큰 비교를 수행한다. 역색인은 미리 구축된 키워드/작성자 맵을 조회하고 후보 k개만 접근한다. 해시 조회 평균 O(1)을 가정하면 조회 및 후보 ID 순회는 O(1+k)에 가깝다. 문자열 해시 및 결과 메시지의 길이에 따른 비용은 추가된다.

대신 COMMIT 시 메시지 토큰 처리와 인덱스 저장 공간이 필요하다. 모든 커밋에 같은 단어가 있으면 k=N이므로 이점이 줄어든다. 10배 커밋 규모에서는 검색 빈도, 후보 수, 저장 메모리와 실제 시간을 측정한다. 이번 시험은 커밋 31개 중 후보 한 개만 Repository.get으로 읽는 것을 계측했다. 대규모 실행 시간 측정은 하지 않았다. 표준 정렬 API 및 그래프 전용 라이브러리를 사용하지 않는다.

## 평가 연결

[B5-2-E06](../evaluation/EVALUATION_GUIDE.md#b5-2-e06) · [B5-2-E09](../evaluation/EVALUATION_GUIDE.md#b5-2-e09) · [B5-2-E16](../evaluation/EVALUATION_GUIDE.md#b5-2-e16) · [B5-2-E17](../evaluation/EVALUATION_GUIDE.md#b5-2-e17)

E06의 SEARCH 부분, E09의 갱신 시점, E16/E17의 비교·확장 질문을 연결한다. E06의 LOG 정렬 부분은 후속 범위다. [추적표](../evaluation/traceability.md) 원문 유지.

## 이해 확인

1. 왜 같은 커밋의 동일 토큰을 한 번만 저장하는가? — 검색 중복을 방지한다.
2. 검색 시 모든 커밋을 확인하는가? — 아니다. 후보만 조회한다.
3. INIT 시 이전 인덱스는? — 초기화한다.
4. 역색인이 항상 빠른가? — 후보가 많으면 비용이 증가하며 구축 비용도 있다.

## 다음 장

제9장. 정렬 알고리즘 직접 구현.
