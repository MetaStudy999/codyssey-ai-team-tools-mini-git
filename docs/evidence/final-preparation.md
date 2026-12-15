# FP01–FP10 최종 평가 준비 기록

2026-12-16 KST. 기준 main: `d44d9d0f4945bd47e0e6cb73060dd30a4118bafd`, tree `302dbf046b772431b17f7a4c6221c2ec82f1a9fd`. [PR #3 병합 후 실제 CI](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/actions/runs/49633228834): Python 3.10·3.12 각각 31/31 PASS, 제품 5개 모듈 실행 줄 279/281(99.3%). [병합 검증 댓글](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/pull/3#issuecomment-7747929035).

이번 작업은 제품 소스와 기존 CLI 명령, 공식 원문·20문항, 13장 교안과 실습, AGENTS 및 backup을 유지한다. 별도 ChatGPT 클라우드 실행 공간에서 순차 수행했다.

| 단계 | 산출물 / 증거 | 상태 |
|---|---|---|
| FP01 | README·평가 안내·최종 리허설의 최신 증거 연결 | DONE |
| FP02 | [핵심 코드 읽기](../design/beginner-code-guide.md) | DONE |
| FP03 | 동일 문서의 명령 실행 흐름과 자식→부모 도식, 실제 출력 대조 | DONE |
| FP04 | [20문항 핵심 답변](../evaluation/quick-review.md) | DONE(자료) |
| FP05 | [최종 리허설](../presentation/final-rehearsal.md)과 최신 CLI 예제 결과 | DONE(자료) |
| FP06 | [독립 검증 지시문](../evaluation/independent-verification.md), 원격 CI는 PR 증거에서 확인 | 별도 모델 NOT_VERIFIED |
| FP07 | 아래 분기·합류 그래프 성능 시험 | PASS |
| FP08 | 기존 31개 + 5개 조건·복구·실행 시험, 실제 실행 줄 커버리지 | PASS |
| FP09 | [README](../../README.md)에서 필수 제품/선택 실습 분리 | DONE |
| FP10 | 학습자 직접 실행·설명·발표·공식 채점 | NOT_VERIFIED |

## 실제 시험 (ChatGPT 클라우드 Python 3.12.16)

- 기준점: `python -B -m unittest -q`: Ran 31 tests; OK.
- 후보: `python -B scripts/coverage_report.py`: Ran 36 tests; OK. TOTAL,279,281,99.3%. CLI 직접 모듈 실행은 하위 프로세스 시험으로 검증했지만 현재 줄 측정에 합산되지 않는다. TYPE_CHECKING 분기는 정적형 분석 전용이다. 전체 분기 커버리지 수치는 측정하지 않았다.
- 신규 시험: 작성자 옵션 공백/누락, 검색 교집합·반복 토큰, 100개 다이아몬드 그래프 기대값 비교, 모듈 직접 실행과 EOF, 선택 명령 오류 후 복구.
- `python -B main.py < examples/basic.txt` 실제 결과(발췌):

```text
mini-git> [feature c000002] Add login feature
mini-git> [main c000003] Add payment feature
mini-git> Path: c000002->c000001->c000003
mini-git> c000001
mini-git> Found 1 commits:
c000002: Add login feature
mini-git> Unknown branch: missing
mini-git> [main c000004] Recovery
```

## 분기·합류 성능

`python -B scripts/benchmark_branches.py` — 선형 이력 성능은 기존 [알고리즘 설계](../design/algorithm-design.md) 참조. 1+3k개의 커밋에 다이아몬드를 반복: 매 단계 좌우 분기 및 두 부모 합류 노드, 간선 4k개. 제품의 저장소 내부 API를 사용하며 CLI MERGE 명령을 추가한 것이 아니다. 모든 간선의 부모 우선 순서, 양방향 경로(좌측 선택 기대값), 조상 전체 집합과 중복 없음이 일치했다. 예열 후 7회 중앙값, 그래프 구축·출력 시간 제외, ms.

| 커밋 | 간선 | LOG | PATH | ANCESTORS | 정확성 |
|---:|---:|---:|---:|---:|---|
| 100 | 132 | 0.031446 | 0.102061 | 0.011897 | PASS |
| 1,000 | 1,332 | 0.356176 | 1.082399 | 0.118305 | PASS |
| 10,000 | 13,332 | 4.113114 | 12.157955 | 1.488588 | PASS |

다이아몬드 반복의 특수한 토폴로지이며 모든 그래프·운영 환경으로 일반화하지 않는다. 10배 증가 시 마지막 구간의 LOG/PATH/ANCESTORS 시간이 각각 약 11.5/11.2/12.6배 증가했다. 반복 경로 요청의 자식 색인 재구축과 출력 비용을 향후 검토할 수 있으나 이번에는 제품 구조를 변경하지 않는다.

PR의 실제 CI 실행 ID와 결과는 PR 본문 또는 댓글로 기록한다. 독립 모델 및 실제 학습자 검증은 별도다.
