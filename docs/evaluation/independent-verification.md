# 독립 재현 검증 지시문 (FP06)

## 적용 상태

ChatGPT 작업 복사본 시험과 GitHub Actions의 별도 Ubuntu 실행 환경을 구분한다. 별도 모델(Codex Cloud)의 블라인드 검증은 실제 실행 ID·원본 응답 확보 전 NOT_VERIFIED다. 아래 지시문을 해당 실행기에 전달할 수 있다. 같은 AI의 자체 검토를 다른 AI의 검증이라 부르지 않는다.

## 검증 요청

대상: MetaStudy999/codyssey-ai-team-tools-mini-git, 검증할 PR의 정확한 head SHA. 읽기 전용으로 시작하고 코드 수정·커밋·병합·배포·추가 패키지 설치를 하지 않는다.

1. git rev-parse HEAD 및 git status --short, python3 --version, 운영체제를 기록한다.
2. docs/mission.md와 docs/evaluation/criteria.md의 원문을 기준으로 소스와 시험을 확인한다. 공식 요구사항·20문항·13장 교안의 변경 여부를 확인한다.
3. 저장소 루트에서 다음 명령을 실행하고 원본 종료 코드와 출력을 보존한다.

```bash
python3 -B -m unittest -v
python3 -B scripts/coverage_report.py
python3 -B main.py < examples/basic.txt
python3 -B scripts/benchmark_branches.py
```

4. 커밋 고유성, 부모 우선 출력, 무방향 최단 경로와 사전순 동률, 조상 중복 방지, 키워드/작성자 검색, 안정 정렬, 금지 API, 오류 뒤 회복을 확인한다.
5. 원본 코드의 조건을 직접 검토하고 기존 시험과 독립적으로 예상값을 도출한다. 실패는 수정하지 말고 입력·출력·재현 방법을 보고한다. 성능 절대 시간은 실행기 간 합격 기준으로 삼지 않는다.
6. 선택 Diff·Merge·두 정렬 비교가 필수 제품 명령인지 별도 실습인지 분리한다.
7. 보고서에 SHA, 실제 실행 ID, 환경, 명령, 종료 코드, 관측 수치, PASS/FAIL/BLOCKED/NOT_VERIFIED, 미해결 문제를 남긴다. 사용자 이해·발표·공식 평가는 검증했다고 표시하지 않는다.

## 종료 기준

기존 정상 기능과 필수 요구사항에 신규 회귀 없음, 시험 성공, 그래프 관측값의 정확성, 자료 연결 확인. 독립 모델 실행 불가 시 명시적으로 미검증으로 유지하고 무한 재시도하지 않는다.
