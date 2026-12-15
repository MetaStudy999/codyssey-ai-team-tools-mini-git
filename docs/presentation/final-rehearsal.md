# 발표 직전 최종 리허설

기존 계획(10장·발표 및 질의응답 약 10분)을 바꾸지 않는다. [발표 대본](script.md) · [시연 절차](demo.md) · [공식 20문항](../evaluation/criteria.md) · [모의 평가](../evaluation/rehearsal.md).

## 1. 시작 전 기술 확인(발표 시간 외)

저장소 루트에서 다음 명령을 실행한다. 직접 입력한 기록과 환경·커밋 ID를 기록한다.

```bash
git rev-parse --short HEAD
python3 --version
python3 -B -m unittest -v
python3 -B main.py < examples/basic.txt
```

- [ ] 현재 대상 후보의 시험 36개 및 실제 GitHub Actions 결과를 확인한다. 기준 main의 병합 후 시험은 31개다.
- [ ] [입문자 코드·그래프](../design/beginner-code-guide.md)와 [공식 20문항 빠른 답변](../evaluation/quick-review.md)을 확인한다.
- [ ] 공통 부모 경로, 검색 결과, 없는 브랜치 오류 및 후속 커밋을 확인한다.
- [ ] 발표용 10장 원고, 터미널, [최종 검증 기록](../evidence/final-preparation.md)을 열어 둔다.
- [ ] 인터넷 또는 실시간 시연이 실패하면 [기존 실제 로그](demo.md)를 대체 증거로 제시한다. 대체 증거임을 명시한다.

## 2. 실제 발표 연습

| 구간 | 연습 |
|---|---|
| 기존 슬라이드 1~3 | 미션 목표·자료구조·모듈 관계를 자기 말로 설명 |
| 4~5 | 같은 커밋 그래프로 LOG·PATH·ANCESTORS를 직접 시연 |
| 6~7 | 시험과 오류 복구 근거를 찾아 설명 |
| 8~10 | 성능 측정 조건, 범위 한계, 질의응답 |

## 3. 전문가 질문 연습

답변 문서를 보지 않고 먼저 30초 이내 핵심 답변을 말한다. 그 후 코드 위치와 시험 증거를 찾아 설명한다.

| 질문 | 찾을 근거 |
|---|---|
| 왜 커밋이 DAG인가? | E12, repository.py의 부모 검증 |
| 부모 우선 출력의 알고리즘은? | E13, graph.py의 parent_first |
| 왜 BFS를 사용하고 왜 무방향인가? | E14, graph.py의 shortest_path |
| 역색인이 언제 빠르고 언제 비용이 커지는가? | E16/E17, search_index.py·성능 실측 |
| 병합 정렬의 안정성과 복잡도는? | E15, sorting.py의 merge_sort |

[문항별 답변](../evaluation/answers.md) · [심화 질문](../evaluation/expert-qa.md) · [재현 절차](../evaluation/reproduction.md)

## 4. 직접 수행 결과 기록

| 날짜·환경·커밋 | 시연 1회 결과 | 본인 설명 확인 | 보완점 및 확인자 |
|---|---|---|---|
| 미실행 | NOT_VERIFIED | NOT_VERIFIED | 학습자 직접 기재 |

자동 시험의 통과와 사람의 공식 채점은 다른 상태이다. 사용자 시연·리허설·공식 채점은 관측 전 완료로 처리하지 않는다.
