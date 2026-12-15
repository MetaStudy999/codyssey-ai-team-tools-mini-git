# 요구사항 → 교안 → 코드 → 시험 → 평가 → 발표

[기존 공식 추적표](../evaluation/traceability.md)의 R/T/E ID와 원문을 유지한다. 아래 표는 빠른 탐색을 위한 보조 색인이다. 평가 답변과 실행 증거, 재현 절차는 각 기존 E-ID에서 확인한다.

| 장 | 실제 구현 | 시험 | 평가 연결 | 슬라이드 |
|---|---|---|---|---|
| 1–2 | [아키텍처](architecture.md) | [소스 제약](../../tests/unit/source_cases.py) | E07/E11 | 01–03 |
| 3–4 | [저장소](../../src/mini_git/repository.py) | [저장소 단위](../../tests/unit/repository_cases.py) | E01/E02/E07/E08/E09/E12/E20 | 03–04 |
| 5 | [그래프](../../src/mini_git/graph.py) | [알고리즘 단위](../../tests/unit/algorithm_cases.py) | E03/E10/E12/E13 | 04 |
| 6 | [최단 경로](../../src/mini_git/graph.py) | 알고리즘 단위 | E04/E14/E18 | 02/04–05 |
| 7 | [조상 탐색](../../src/mini_git/graph.py) | 알고리즘 단위 | E05/E10/E18 | 04–05 |
| 8 | [역색인](../../src/mini_git/search_index.py) | 저장소 단위 | E06/E09/E16/E17 | 02/04–05 |
| 9 | [정렬](../../src/mini_git/sorting.py) | 알고리즘 단위 | E06/E15/E19 | 02/04 |
| 10 | [CLI](../../src/mini_git/cli.py) | [명령 통합](../../tests/integration/command_cases.py) | E01/E02/E06/E11 | 03/05 |
| 11 | 전 모듈 | [시험 안내](../../tests/README.md) | E03–E06/E15–E17/E20 | 05–07 |
| 12 | [선택 실습](../labs/12-optional-diff-merge-and-sorting.md) | 별도 실습; 제품 범위 아님 | 확장 설명 | 08 |
| 13 | [README](../../README.md) | [검증 근거](../evidence/kp-verification.md) | E11 및 전체 정리 | 09–10 |

슬라이드 번호는 기존 [슬라이드 원고](../presentation/slides.md)를 가리킨다. [발표 대본](../presentation/script.md), [시연](../presentation/demo.md), [리허설](../evaluation/rehearsal.md)을 연결한다. 학습자 직접 설명과 공식 채점은 시험 통과와 구분한다.
