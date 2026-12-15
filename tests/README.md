# 시험 지도

저장소 루트에서 `python -B -m unittest -v`를 실행한다. 루트 `test_mini_git.py`는 과거 명령을 지원하는 모음이다. 하위 `*_cases.py`는 중복 자동 발견을 피하기 위한 이름이며 개별 모듈도 `python -m unittest tests.unit.repository_cases -v`처럼 실행할 수 있다.

| 분류 | 실제 코드 |
|---|---|
| 단위: 저장소 | [repository_cases.py](unit/repository_cases.py) |
| 단위: 그래프·정렬 | [algorithm_cases.py](unit/algorithm_cases.py) |
| 단위: 금지 API 및 3.10 문법 | [source_cases.py](unit/source_cases.py) |
| 통합: 명령 입력·상태 보호 | [command_cases.py](integration/command_cases.py) |
| 통합: 옛 import·시간대 오류·커밋·브랜치·HEAD·검색 색인 보호·REPL | [contract_cases.py](integration/contract_cases.py) |
| 최종 추가 시험 | [final_prep_cases.py](integration/final_prep_cases.py) |
| 전체 실행(E2E): 실제 하위 프로세스 | [process_cases.py](e2e/process_cases.py) |

[요구사항·평가 추적표](../docs/evaluation/traceability.md) · [검증 기록](../docs/evidence/kp-verification.md)


## 실행 줄 커버리지(Line Coverage)

```bash
python -B scripts/coverage_report.py
```

외부 패키지 없이 Python 표준 라이브러리 trace로 전체 시험을 실행하고 제품 5개 모듈의 실행 가능한 줄 중 실제 실행된 줄의 수를 보고한다. 테스트 실패 시 종료 코드 1을 반환하며, 특정 모듈의 추적 자체가 누락되면 오류로 처리한다. 별도 분기 커버리지(branch coverage)나 하위 프로세스 코드의 추적은 포함하지 않는다. 실제 프로세스 시험 자체는 기존 시험에 포함되어 있다. [후속 검증 기록](../docs/evidence/quality-followup.md).
