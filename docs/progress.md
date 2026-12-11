# B5-2 진행 관리

- 기준: 2026-12-12 문서 표준화 V1.3.0. [미션](mission.md) · [평가](evaluation/criteria.md) · [추적표](evaluation/traceability.md) · [README](../README.md).
- 과거 18장 고정 조건 취소, 신규 13장 재설계. 이전 제1장 교안·공식 미션·평가 원문 및 백업 보존. 문서 완료와 실제 구현·실행·학습자 이해도는 별개.

| 단계 | 상태 | 근거 |
|---|---|---|
| 01 미션 원문 분석 | DONE | 제공 원문 확보 |
| 02 공식 평가항목 분석 | DONE | 20개 원문·ID 유지 |
| 03 평가 대응 사전 설계 | DONE | 답변·근거·재현·심화 초안 20개, 시험 미실시 |
| 04 학습 목차 검토 및 연결 | DONE | 현행 13장과 평가 ID 연결 |
| 05 장별 따라하기 교안 | COMPLETE | 현행 13장 중 제1~13장 작성 완료 (13/13); 기존 자료 유지 |
| 06 장별 실습 및 개발 | IN_PROGRESS | 실습 문서 13/13 작성 완료; CLI 프로세스 3/3 및 회귀 14/14 PASS; 실제 제출 및 인수 NOT_VERIFIED |
| 07 실제 검증 및 근거 확보 | NOT_VERIFIED | 시험 0건 |
| 08 평가 대응 자료 최종 완성 | IN_PROGRESS | DRAFTED 20/20, 실제 증거·시연 미확인 |
| 09 발표 및 포트폴리오 제작 | TODO | 미작성 |
| 10 독립 모의 평가 및 최종 인수 | TODO | 사용자 수행 미실시 |

## 문서 표준화
초기 표준화 6종 반영 후 사용자 요청에 따라 AGENTS/README_TEMPLATE/README/mission-profile/progress 5종 갱신. 추적표·공식 원문·백업 유지. 이번 범위는 구현·배포·실습이 아니다. 다음 작업은 승인된 장 또는 요청 범위만 수행한다.

## 이전 이력
[표준화 전 진행 기록](https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git/blob/7103b588a8575599a0b41c888c3d45587a2aa64a/docs/progress.md). [기존 자료](../backup/).

## 평가 우선 적용
[평가 현장 안내](evaluation/EVALUATION_GUIDE.md). DRAFTED 20/20, 실제 VERIFIED/REPRODUCED/REHEARSED/READY 각 0/20. 다음은 장별 교안·실습과 해당 평가 자료 보완이다.

## 현행 제1장 작성 기록

- [교안](chapters/01-mission-and-version-control.md) · [실습](labs/01-mission-and-version-control.md): 문서 작성 완료.
- 관련 기초 평가 ID: B5-2-E01, B5-2-E02, B5-2-E03, B5-2-E04, B5-2-E05, B5-2-E07, B5-2-E08, B5-2-E12, B5-2-E13, B5-2-E14. 기존 추적표 및 공식 원문 유지.
- 실제 명령 실행·미션 구현·시험 증거·학습자 숙달: NOT_VERIFIED. 다음: 제2장. 개발환경과 시스템 설계.

## 현행 제2장 작성 기록

- [교안](chapters/02-environment-and-system-design.md) · [실습](labs/02-environment-and-system-design.md): 작성 완료.
- 관련 기초·설계 평가 ID: B5-2-E01, B5-2-E02, B5-2-E07, B5-2-E08, B5-2-E09, B5-2-E10, B5-2-E11, B5-2-E12, B5-2-E15, B5-2-E16. 기존 추적표 및 공식 원문 유지.
- 실제 구현·사용자 환경 실행·증거·학습자 숙달: NOT_VERIFIED. 다음: 제3장. 커밋 노드와 저장소 자료구조.

## 현행 제3장 작성 기록

- [교안](chapters/03-commit-node-and-repository.md) · [실습](labs/03-commit-node-and-repository.md): 작성 완료.
- 독립 예제 Python 3.13.5 시험 9/9 PASS, 코드 해시 및 조건은 실습 문서에 기록.
- B5-2-E01/E02/E07/E08/E11/E12/E17/E20 연계. 원문·추적표 유지. 실제 CLI·브랜치 갱신·그래프 탐색·역색인·사용자 숙달 NOT_VERIFIED.
- 다음: 제4장. 초기화·브랜치·커밋 명령 구현.

## 현행 제4장 작성 기록

- [교안](chapters/04-init-branch-commit.md) · [실습](labs/04-init-branch-commit.md): 작성 완료.
- Python 3.13.5 독립 시험 9/9 PASS. 코드 지문 및 조건은 실습 문서 참조.
- 평가 ID: B5-2-E01, B5-2-E02, B5-2-E07, B5-2-E09. 공식 추적표 유지, 통합·사용자 숙달 NOT_VERIFIED.
- 다음: 제5장. 그래프 구조와 부모 우선 로그.

## 현행 제5장 작성 기록

- [교안](chapters/05-graph-and-parent-first-log.md) · [실습](labs/05-graph-and-parent-first-log.md): 작성 완료.
- Python 3.13.5 독립 시험 9/9 PASS. 코드 지문·조건은 실습 문서에 기록.
- 평가 ID: B5-2-E03, B5-2-E10, B5-2-E12, B5-2-E13, B5-2-E19. 공식 추적표 유지. 통합 및 사용자 숙달 NOT_VERIFIED.
- 다음: 제6장. 최단 경로 탐색.

## 현행 제6장 작성 기록

- [교안](chapters/06-shortest-path-search.md) · [실습](labs/06-shortest-path-search.md): 작성 완료.
- 독립 시험 10/10 PASS, 코드 지문·시험 조건은 실습 문서 참조.
- 평가 ID: B5-2-E04, B5-2-E10, B5-2-E14, B5-2-E17, B5-2-E18. 공식 추적표 보존. 전체 통합 및 사용자 숙달 NOT_VERIFIED.
- 다음: 제7장. 조상 커밋 탐색.

## 현행 제7장 작성 기록

- [교안](chapters/07-ancestor-search.md) · [실습](labs/07-ancestor-search.md): 작성 완료.
- 독립 시험 10/10 PASS, 코드 지문·조건은 실습 문서 참조.
- 평가 ID: B5-2-E05, B5-2-E10, B5-2-E18. 공식 추적표 유지. 전체 통합 및 사용자 숙달 NOT_VERIFIED.
- 다음: 제8장. 역색인 기반 검색.

## 현행 제8장 작성 기록

- [교안](chapters/08-inverted-index-search.md) · [실습](labs/08-inverted-index-search.md): 완료.
- 독립 시험 10/10 PASS. 코드 지문·조건은 실습 문서 참조.
- 평가 ID: B5-2-E06, B5-2-E09, B5-2-E16, B5-2-E17. 공식 추적표 유지. 전체 통합 및 사용자 숙달 NOT_VERIFIED.
- 다음: 제9장. 정렬 알고리즘 직접 구현.

## 현행 제9장 작성 기록

- [교안](chapters/09-manual-sorting.md) · [실습](labs/09-manual-sorting.md): 작성 완료.
- 독립 정렬 시험 10/10 PASS, 평가 ID B5-2-E06, B5-2-E15, B5-2-E17, B5-2-E19. 원문·추적표 유지.
- 전체 CLI 및 사용자 숙달 NOT_VERIFIED. 다음: 제10장. CLI·REPL 및 오류 표준.

## 현행 제10장 작성 기록

- [교안](chapters/10-cli-repl-and-errors.md) · [실습](labs/10-cli-repl-and-errors.md): 작성 완료.
- CLI 통합 8/8 PASS, E01/E06 연결. 최소 버전 및 최종 인수·사용자 숙달 NOT_VERIFIED.
- 원문·추적표 유지. 다음: 제11장. 통합 실습 및 검증.

## 현행 제11장 작성 기록

- [교안](chapters/11-integration-and-verification.md) · [실습](labs/11-integration-and-verification.md): 작성 완료.
- 통합 8/8 PASS, 100/1000개 커밋 실측. 평가 ID B5-2-E03, B5-2-E04, B5-2-E05, B5-2-E06, B5-2-E15, B5-2-E16, B5-2-E17, B5-2-E20. 최소 버전·최종 인수·사용자 숙달 NOT_VERIFIED.
- 다음: 제12장. 선택 과제: 비교·병합·정렬 성능.

## 현행 제12장 작성 기록

- [교안](chapters/12-optional-diff-merge-and-sorting.md) · [실습](labs/12-optional-diff-merge-and-sorting.md): 작성 완료.
- 선택 6/6 및 기존 통합 8/8 PASS. 정렬 100/500/1000개 실측. E15/E17 보충 근거, 새 필수 항목 없음.
- 다음: 제13장. 제출물 및 기술 설명 정리. 실제 사용자 숙달 NOT_VERIFIED.

## 현행 제13장 작성 기록

- [교안](chapters/13-deliverables-and-technical-explanation.md) · [실습](labs/13-deliverables-and-technical-explanation.md): 작성 완료. 전체 13/13장 완료.
- 신규 CLI 프로세스 3/3 및 기존 회귀 14/14 PASS. 공식 E11 연결, 이전 문항 복습 안내. 원문·추적표 보존.
- 실제 제출·최소 Python 버전·사용자 숙달 NOT_VERIFIED. 다음: 실제 검증 및 근거 확보(07). 추가 장은 작성하지 않는다.
