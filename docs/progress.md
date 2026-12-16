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
| 06 장별 실습 및 개발 | DONE | 실습 13/13과 저장소에서 실행 가능한 필수 CLI 구현 |
| 07 실제 검증 및 근거 확보 | DONE | Python 3.10.22·3.12.3에서 T01~T11 PASS. 버전별 22/22, 터미널 통합 2/2, 직전 실습 회귀 17/17 |
| 08 평가 대응 자료 최종 완성 | DONE | 평가 20/20의 실제 코드·시험, 재현 명령, 답변, 기술 설명 연결 |
| 09 발표 및 포트폴리오 제작 | DONE | 슬라이드 10장, 발표 대본, 실제 로그를 담은 시연 절차, 포트폴리오 문서 작성 |
| 10 독립 모의 평가 및 최종 인수 | NOT_VERIFIED | 20개 모의 평가 질문과 학습자 체크리스트 준비. 학습자 직접 수행 및 독립 인수 미실시 |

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

## MISSION-DEV-20261212-01

2026-12-12 KST, 기존 Codex 세션의 `codyssey-ai-team-tools-mini-git` 저장소 루트에서 순차 수행했다. 시작 시 로컬 `main`은 `87ca0df312134d7a0a5abf0e4bcb4e7b5a7e796d`였고 기존 미추적 `.venv/`가 있었다. `git ls-remote --symref origin HEAD 'refs/heads/*' 'refs/tags/*'`로 원격을 확인하고 `git fetch --no-tags origin refs/heads/main:refs/remotes/origin/main`을 실행했다. 원격 `main`의 `b4ed2160fc4fca9ca78a97db85e772e68a629574`에서 `mission-dev/b5-2-20261212-01`을 만들었다. 원격은 `https://github.com/MetaStudy999/codyssey-ai-team-tools-mini-git.git`이다. 로컬 `main`과 `.venv/`를 보존했다.

### 단계 06 실제 구현

- [main.py](../main.py)에서 대화형 명령과 오류 처리를 실행한다. [repository.py](../repository.py)의 메모리 저장소는 커밋, 브랜치, HEAD 및 현재 작성자를 관리한다.
- [graph.py](../graph.py)에서 부모 우선 로그, 무방향 너비 우선 탐색(BFS), 부모 방향 조상 탐색을 수행한다. [search_index.py](../search_index.py)는 커밋을 추가할 때 키워드와 작성자를 색인한다. [sorting.py](../sorting.py)는 날짜·작성자 기준의 안정 병합 정렬을 제공한다.
- 제10~13장 실습의 알고리즘과 CLI 흐름을 재사용했다. `Invalid args`를 적용하고, 재초기화부터 다음 커밋까지 ID가 이어지도록 했다. 공백 포함 검색어는 색인된 후보 안에서 연속된 토큰으로 처리한다. PATH는 BFS 거리만 저장하고 사전순 최소 경로를 한 번 복원한다.
- 선택 과제는 기존 제12장 실습에서 회귀 시험했다. 실행 프로그램의 범위는 메모리의 커밋 메타데이터다. 공식 미션·평가 원문, 교안·실습 13장, 백업 파일을 보존했다.
- 검증 대상 구현 커밋은 `c80fdaa68efd6ba8984bb1c3bef2dbae93d36d3e`다. 이 진행 기록과 평가 자료는 같은 브랜치의 후속 커밋에 있다.

### 단계 07 실제 시험

환경은 Ubuntu 24.04.5 LTS, x86_64, Python 3.12.3이다. 아래 로컬 CLI에는 가상 사용자와 메모리 커밋을 입력했다. 자동 시험의 실제 CLI 프로세스 실행은 별도 subprocess 세 건이다.

| 명령 또는 실행 | 실제 결과 | 상태 |
|---|---|---|
| `python3 -B -m unittest -v` | 22/22. 메모리 시험 18개, 실제 CLI 프로세스 3개, 소스 검사 1개. 5개 노드의 DAG 1,024개에서 시작·끝 25,600쌍을 모든 단순 경로와 대조 | PASS |
| `python3 -B main.py`에 아래 표준 입력 전달 | 종료 코드 0. 양방향 경로, 단절, 조상, 검색, 정렬, 오류 출력을 확인 | PASS |
| 격리 폴더에서 `python3 -B -m unittest -v test_acceptance test_bonus_git test_submission` | 제11~13장 코드 블록을 복원해 통합 8개, 선택 6개, CLI 3개 통과. 기존 실습 코드의 결과 | PASS |
| `python -B -m unittest -v` | 기본 PATH에 `python` 실행 파일이 없어 종료 코드 127. 같은 시험을 `python3`로 실행해 통과 | FAIL (명령 별칭) |
| `PYTHONDONTWRITEBYTECODE=1 PATH="$PWD/.venv/bin:$PATH" python main.py` | 기존 가상환경의 Python 3.12.3으로 `INIT Alice`, `COMMIT root`, `LOG`, `EXIT`를 실행. 종료 코드 0, `c000001` 커밋과 로그 출력 확인 | PASS |
| Python 3.10 인터프리터로 실제 실행 | 로컬에 해당 버전이 없어 실행하지 못했다. Python 3.10 문법 파싱은 소스 검사에서 통과 | NOT_VERIFIED |
| 학습자 환경에서 직접 재현·설명·공식 채점 | 사용자가 직접 수행한 결과는 이 세션에서 확인할 수 없다 | NOT_VERIFIED |

CLI 실행 입력은 다음과 같다.

```bash
python3 -B main.py <<'EOF'
init "Alice Kim"
branch isolated
commit "Initial commit"
branch feature
switch feature
commit "Add login feature"
switch main
commit "Add payment feature"
switch isolated
commit island
LOG
PATH c000002 c000003
PATH c000001 c000004
ANCESTORS c000002
SEARCH "login feature"
SEARCH --author="Alice Kim"
LOG --sort-by=date
LOG --sort-by=author
SWITCH absent
COMMIT "
QUIT
EOF
```

실제 기본 LOG의 순서는 `c000001`, `c000004`, `c000002`, `c000003`이었다. 연결된 경로는 `Path: c000002->c000001->c000003`, 단절 경로는 `No path`, 조상은 `c000001`이었다. 검색은 `Found 1 commits:`와 `Found 4 commits:`를 출력했다. 날짜 및 작성자 로그는 모두 `c000001`~`c000004` 순서였고, 서로 다른 작성자 및 날짜를 주입한 자동 시험에서도 정렬 기준을 확인했다. 오류 출력은 `Unknown branch: absent`, `Invalid args`였다.

#### 검색 및 10배 입력 실측

동일 환경에서 선형 커밋을 100개와 1,000개 만들고 `needle`은 최초 커밋 하나에 넣었다. 색인 조회와 전체 메시지 순회가 같은 한 건을 반환하는지 확인했다. 메모리 결과 생성까지 `perf_counter`로 9회 측정한 중앙값(ms)이며 터미널 출력 시간은 제외한다.

| 커밋 수 | 색인 조회 | 전체 순회 | 기본 LOG | 양 끝 PATH | 날짜 정렬 LOG |
|---:|---:|---:|---:|---:|---:|
| 100 | 0.001 | 0.012 | 0.166 | 0.185 | 0.260 |
| 1,000 | 0.001 | 0.123 | 1.732 | 1.723 | 2.834 |

```bash
python3 -B - <<'PY'
from statistics import median
from time import perf_counter
from main import MiniGit

for size in (100, 1000):
    git = MiniGit()
    git.execute('INIT Alice')
    for i in range(size):
        git.execute('COMMIT ' + ('needle' if i == 0 else 'ordinary'))
    indexed = lambda: git.repo.search_keyword('needle')
    scan = lambda: [node for node in git.repo.commits.values()
                    if 'needle' in node.message.lower().split()]
    assert indexed() == scan() and len(indexed()) == 1
    operations = {'index': indexed, 'scan': scan, 'LOG': lambda: git.execute('LOG'),
                  'PATH': lambda: git.execute(f'PATH c000001 c{size:06d}'),
                  'sort-date': lambda: git.execute('LOG --sort-by=date')}
    for label, run in operations.items():
        samples = []
        for _ in range(9):
            start = perf_counter()
            run()
            samples.append((perf_counter() - start) * 1000)
        print(f'{size} {label} {median(samples):.3f} ms')
PY
```

### 단계 08 평가 ID별 근거

아래는 현재 코드와 로컬 시험에 연결한 20문항이다. 시험 이름은 [test_mini_git.py](../test_mini_git.py)에 있다. E18~E20의 조건 변경은 현재 기능 시험을 바탕으로 한 기술 설명이다. [최종 답변](evaluation/answers.md) · [요구사항 추적표](evaluation/traceability.md) · [시험 재현](evaluation/reproduction.md)

| 평가 ID | 실제 코드·시험 및 설명 근거 |
|---|---|
| B5-2-E01 | `Repository.reset`, `test_initial_state`, 실제 CLI의 `main`과 `Alice Kim` 출력 |
| B5-2-E02 | `Repository.branch/switch/commit`, `test_branch_updates_only_its_tip`, 실제 분기 출력 |
| B5-2-E03 | `parent_first`, `test_parent_first_checks_every_edge_in_shuffled_graph`, 실제 LOG 순서 |
| B5-2-E04 | `shortest_path`, 동률·동일 노드·단절 시험 및 25,600쌍 대조, CLI의 `No path` |
| B5-2-E05 | `ancestors`, `test_all_ancestors_without_duplicates_or_child_edges`, CLI 조상 출력 |
| B5-2-E06 | `SearchIndex`, `merge_sort`, 구문·작성자 검색 및 독립 날짜/작성자 정렬 시험 |
| B5-2-E07 | `Repository` 상태와 메모리 그래프, 초기화·브랜치 끝 시험 |
| B5-2-E08 | `Repository.get/_next_hash`, `test_ids_are_reproducible_and_collision_is_skipped` |
| B5-2-E09 | `Repository.add_commit`, `SearchIndex.add`, 중복 토큰·잘못된 부모 등록의 인덱스 보존 시험 |
| B5-2-E10 | `graph.py` 공유 커밋 맵 및 `child_index`, `test_full_flow_through_entry_point` |
| B5-2-E11 | `Commit`, `Repository`, `MiniGit`와 알고리즘 함수 문서 문자열, README 및 소스 검사 |
| B5-2-E12 | `add_commit`의 기존 부모 검사·불변 노드, 잘못된 부모 및 `test_topological_log_detects_a_cycle` |
| B5-2-E13 | `parent_first`의 진입 차수, 순서를 뒤집은 다중 부모 DAG의 모든 간선 검증 |
| B5-2-E14 | `neighbors/shortest_path`의 양방향 간선과 BFS 거리, 형제 경로 및 사전순 동률 시험 |
| B5-2-E15 | `merge_sort`의 평균·최악 `O(n log n)`과 왼쪽 동률 처리, 안정성 및 금지 API 검사 |
| B5-2-E16 | `SearchIndex.keyword_ids/author_ids`, 후보 조회와 전체 순회의 결과 일치 및 위 실측 |
| B5-2-E17 | 위 100/1,000개 실측과 `child_index`, 로그 정렬의 비용 분석. 메모리 사용량은 미측정 |
| B5-2-E18 | 형제 PATH와 부모 방향 `ANCESTORS`의 차이를 `shortest_path` 및 `ancestors`로 설명 |
| B5-2-E19 | `test_log_date_and_author_orders_are_independent_of_parent_order`의 작성자-부모 충돌 자료로 위상 정렬 대기열의 우선순위 설명 |
| B5-2-E20 | 새 세션 재현, 충돌 후보 건너뛰기, 재초기화 ID 유지 시험을 바탕으로 난수 ID 사용 시의 시험 설계 설명 |

이 시점에 Python 3.10 실제 실행과 학습자 환경의 직접 재현·설명·채점이 남았다. 실제 제출, 발표, 외부 배포는 `NOT_VERIFIED`였다. [후속 검증](#mission-next-20261212-02)

## MISSION-NEXT-20261212-02

2026-12-12 KST, 기존 Codex 세션의 `mission-dev/b5-2-20261212-01`에서 순차 수행했다. 시작 시 로컬 HEAD와 GitHub 작업 브랜치의 SHA는 모두 `99b19caa0424221194595e648edc0c102d1df0b1`이었다. 기존 미추적 `.venv/`가 있었고 추적 파일의 작업 중 변경은 없었다. 공식 미션·평가 원문과 13장·20개 ID, 직전 구현 커밋 `c80fdaa68efd6ba8984bb1c3bef2dbae93d36d3e`을 대조했다. 필수 구현 누락은 발견되지 않아 이번 변경은 검증 문서에 한정했다.

### 단계 07 후속 실제 시험

Ubuntu 24.04.5 LTS x86_64에서 시스템 Python 3.12.3과 `/tmp`에서 빌드한 CPython 3.10.22를 사용했다. 공식 소스의 SHA-256을 대조한 뒤 임시 폴더에서 `configure`와 `make`를 실행했다. 기본 샌드박스에서는 DNS 조회가 실패해 승인을 받은 다운로드를 사용했다. [CPython 3.10.22 공식 소스와 SHA-256](https://www.python.org/downloads/release/python-31022/)

아래 블록은 저장소 루트에서 임시 인터프리터를 준비하고 두 버전의 시험을 실행하는 명령이다.

```bash
b52_build=$(mktemp -d /tmp/b5-2-python310.XXXXXX)
(
    cd "$b52_build" &&
    curl --fail --show-error --silent --location --max-time 45 \
        --output Python-3.10.22.tar.xz \
        https://www.python.org/ftp/python/3.10.22/Python-3.10.22.tar.xz &&
    printf '%s  %s\n' c61fe9b1a1a7ec2a0b0388e664187c378a5325a89e3606d220abf5bdfccb2543 Python-3.10.22.tar.xz |
        sha256sum --check &&
    tar -xJf Python-3.10.22.tar.xz &&
    cd Python-3.10.22 &&
    ./configure --without-ensurepip > ../configure.log 2>&1 &&
    make -j4 > ../build.log 2>&1
) &&
B52_PYTHON310="$b52_build/Python-3.10.22/python" &&
"$B52_PYTHON310" --version &&
"$B52_PYTHON310" -B -m unittest -v &&
python3 --version &&
python3 -B -m unittest -v
```

| 실제 실행 | PASS | FAIL | 관측 근거 |
|---|---:|---:|---|
| `python3 -B -m unittest -v` (3.12.3) | 22 | 0 | `Ran 22 tests in 0.306s`, `OK` |
| `"$B52_PYTHON310" -B -m unittest -v` (3.10.22) | 22 | 0 | `Ran 22 tests in 0.373s`, `OK` |
| 아래 가상 터미널 통합 흐름 (3.10.22 및 3.12.3) | 2 | 0 | 두 버전 모두 종료 코드 0. 같은 입력으로 정상 출력, 오류, 복구 확인 |

두 자동 시험 실행은 각각 메모리 시험 18개, 실제 CLI 프로세스 3개, 소스 검사 1개를 포함한다. 각 버전에서 DAG 1,024개의 경로 25,600쌍을 대조했다. `SourceTests`와 실행 모듈 5개를 확인한 결과 그래프 전용 라이브러리 및 금지 표준 정렬 API 사용이 없었다. 터미널 통합은 가상 사용자 및 가상 커밋을 사용한 실제 프로세스 시험이다. [시험 코드](../test_mini_git.py) · [요구사항별 시험](evaluation/traceability.md)

다음 명령은 `B52_PYTHON`에 초기에 `"$B52_PYTHON310"`을, 두 번째에는 `python3`를 지정해 실행한다. `script -e`는 실제 하위 프로세스의 종료 코드를 전달한다.

```bash
export B52_PYTHON="$B52_PYTHON310"
script -q -e -E never -c 'exec "$B52_PYTHON" -B main.py' /dev/null <<'EOF'
iNiT "김 민지"
BRANCH island
COMMIT "공통 루트"
BRANCH feature
SWITCH feature
COMMIT "로그인 수정"
SWITCH main
COMMIT "결제 수정"
SWITCH island
COMMIT "분리 루트"
LOG
PATH c000002 c000003
PATH c000001 c000004
ANCESTORS c000002
SEARCH "로그인 수정"
SEARCH --author="김 민지"
LOG --sort-by=date
LOG --sort-by=author
SWITCH missing
PATH c000001 missing
COMMIT "
SWITCH main
COMMIT "오류 후 복구"
ANCESTORS c000005
QUIT
COMMIT must-never-run
EOF
```

두 버전 모두 첫 기본 LOG에서 `c000001`, `c000004`, `c000002`, `c000003` 순으로 출력했다. 날짜·작성자 옵션 출력은 `c000001`~`c000004` 순이었으며, 서로 다른 날짜·작성자 기준은 별도의 자동 시험에서 순서까지 검증했다. `QUIT` 뒤의 커밋은 출력에 나타나지 않았다. 다음은 Python 3.10.22의 실제 출력 일부다.

```text
Current user: 김 민지
mini-git> [feature c000002] 로그인 수정
mini-git> Path: c000002->c000001->c000003
mini-git> No path
mini-git> c000001
mini-git> Found 1 commits:
c000002: 로그인 수정
mini-git> Found 4 commits:
```

```text
mini-git> Unknown branch: missing
mini-git> Unknown commit: missing
mini-git> Invalid args
mini-git> Switched to branch: main
mini-git> [main c000005] 오류 후 복구
mini-git> c000003
c000001
```

### 단계 08 후속 평가 근거

| 평가 ID | 후속 검증 결과 |
|---|---|
| B5-2-E01 | 두 버전에서 `INIT`의 HEAD·main·작성자 상태 및 한글 사용자명 출력 PASS |
| B5-2-E02 | 두 버전에서 브랜치 전환과 독립된 브랜치 끝, CLI 분기 출력 PASS |
| B5-2-E03 | 두 버전에서 모든 부모의 선후 검사 및 터미널의 기본 LOG PASS |
| B5-2-E04 | 두 버전에서 동률·단절·동일 노드 및 경로 25,600쌍 대조 PASS |
| B5-2-E05 | 두 버전에서 다중 부모·조상 중복 제거 및 터미널의 조상 출력 PASS |
| B5-2-E06 | 두 버전에서 한글 검색구·작성자, 날짜·작성자별 정렬 시험 PASS |
| B5-2-E07 | 두 버전에서 커밋·브랜치·HEAD·작성자 상태의 초기화 및 독립성 시험 PASS |
| B5-2-E08 | 두 버전에서 ID 사전 조회·충돌 회피 및 재초기화 후 유일성 시험 PASS |
| B5-2-E09 | 두 버전에서 커밋 추가 시 색인, 중복 토큰과 오류 후 색인 상태 시험 PASS |
| B5-2-E10 | 두 버전에서 동일한 저장소의 LOG·PATH·ANCESTORS 처리 PASS |
| B5-2-E11 | 실행 모듈 문서 문자열 수동 검토 및 두 버전의 실행 진입점·소스 제약 검사 PASS |
| B5-2-E12 | 두 버전에서 기존 부모 검사와 위상 정렬의 순환 검출 PASS |
| B5-2-E13 | 두 버전에서 입력 순서를 뒤집은 다중 부모 그래프의 위상 순서 PASS |
| B5-2-E14 | 두 버전에서 양방향 최단 거리와 사전순 동률 처리 PASS |
| B5-2-E15 | 두 버전에서 정렬 안정성·빈 입력·금지 API 검사 PASS. 평균·최악 복잡도는 코드 근거 |
| B5-2-E16 | 두 버전에서 후보 조회 PASS. [기존 색인·순회 비교 실측](#검색-및-10배-입력-실측)을 유지 |
| B5-2-E17 | 동일 구현을 대상으로 한 [기존 100/1,000개 실측](#검색-및-10배-입력-실측)이 병목 설명 근거. 이번에는 시간과 메모리 사용량 미측정 |
| B5-2-E18 | 두 버전의 현재 PATH·ANCESTORS 시험 PASS. 부모 방향 전용 PATH의 차이는 REFERENCE |
| B5-2-E19 | 두 버전의 현재 LOG 및 작성자 옵션 순서 시험 PASS. 위상 제약이 추가된 작성자 정렬 전략은 REFERENCE |
| B5-2-E20 | 두 버전의 현재 카운터 재현성과 충돌 회피 시험 PASS. 난수 ID 시험 전략은 REFERENCE |

공식 필수 코드 잔여 업무는 0건, 요구사항 로컬 검증은 11/11이다. 평가 ID 20/20의 근거는 [평가 근거](evaluation/evidence.md)에 연결했다. 학습자 직접 재현·설명, 독립 모의 평가, 공식 채점·제출은 `NOT_VERIFIED`다.

## MISSION-FINAL-PREP-20261212-03

2026-12-12 KST, 기존 Codex 세션과 `mission-dev/b5-2-20261212-01`에서 진행했다. 시작 시 로컬 HEAD와 GitHub 작업 브랜치는 모두 `dd8953425114c426360117c1facbb4e1aa2823e3`이었다. 기존 미추적 `.venv/`를 보존했다. 제품 구현 `c80fdaa68efd6ba8984bb1c3bef2dbae93d36d3e`와 직전 두 Python 버전의 실제 검증 기록을 사용했다. B5-2 목차 13장과 평가 추적 ID 20개, 공식 원문을 유지했다.

### 단계 08 평가 자료 연결

평가 ID 20/20에서 실제 코드·관측 결과, 재현 명령, 답변, 기술 설명을 연결했다. E18~E20은 현재 제품의 검증된 동작을 근거로 가정의 조건 변경을 설명한다. 현재 과제의 기술 상태는 `VERIFIED`이며, 학습자 직접 설명·공식 평가 상태는 `NOT_VERIFIED`다. [평가 추적표](evaluation/traceability.md) · [기술 설명](evaluation/explanations.md) · [근거](evaluation/evidence.md)

### 단계 09 발표 및 포트폴리오

- [슬라이드 원고](presentation/slides.md)는 목표, 기술 선택, 아키텍처, 핵심 기능, 실행 시연, 시험·평가 근거, 문제 해결, 한계, 실행 방법, 질의응답 순으로 구성했다.
- [발표 대본](presentation/script.md)은 발표와 질의응답에 제안 시간 10분을 배정하고 슬라이드별 발화문, 화면 전환, 질의응답을 연결했다.
- [CLI 시연 절차](presentation/demo.md)는 실제 검증의 입력 순서와 Python 3.10.22의 출력 발췌를 포함한다. 발표 중 문제가 생길 때는 같은 문서의 기존 실행 로그를 대체 화면으로 사용한다.
- [포트폴리오 요약](presentation/portfolio.md)은 설계 선택, 실측 결과·조건, 제품 범위와 수행 근거를 담는다. 학습자 개인 기여는 확인된 직접 수행 기록을 바탕으로 기재한다.

### 단계 10 모의 평가 준비

[모의 평가 질문](evaluation/rehearsal.md)은 기존 공식 문항과 후속 질문을 유지한다. [학습자 체크리스트](evaluation/checklist.md)는 각 문항의 직접 재현 또는 근거 확인과 기술 설명을 별개로 기록한다. 독립 모의 평가, 학습자 직접 재현·설명, 공식 채점 및 제출은 `NOT_VERIFIED`다. 이 조건을 해소하려면 학습자가 체크리스트에 맞춰 직접 시연하고 설명한 결과를 기록해야 한다.

### 시험 기록 및 변경 파일

| 명령 또는 자료 | 결과 |
|---|---|
| 직전 `python3 -B -m unittest -v` 및 `"$B52_PYTHON310" -B -m unittest -v` | Python 3.12.3과 3.10.22 각각 PASS 22 / FAIL 0. [직전 실제 시험](#단계-07-후속-실제-시험) |
| 직전 `script -q -e -E never -c 'exec "$B52_PYTHON" -B main.py' /dev/null`에 검증 입력 전달 | PASS 2 / FAIL 0. [실제 화면에 쓸 로그](presentation/demo.md#대체-화면용-실제-로그) |
| 이번 변경의 `pandoc --from=gfm --to=html5`, 문항·앵커·시연 로그 대조 및 `git diff --check` | PASS. Markdown 11개 렌더링, 링크·앵커, 슬라이드 순서 10개, 13장 목차, 기존 문항 20개, 미체크 항목 40개, CLI 입력과 실제 출력 발췌를 확인했다. |

이번 범위의 제품 시험 신규 실행은 0건이다. 변경 파일은 `README.md`, `docs/progress.md`, `docs/presentation/{slides,script,demo,portfolio}.md`, `docs/evaluation/{EVALUATION_GUIDE,traceability,explanations,rehearsal,checklist}.md`다. 기존 공개 개발 브랜치에 이번 자료를 푸시하는 승인을 받았다.

## MISSION-B52-KP01-KP10-20261216

기존 main 기준점의 필수 기능을 유지하면서 저장소를 분류하고 설계·평가·발표 연결을 보완했다. [구조 개선 검증 기록](evidence/kp-verification.md)과 [통합 설계](design/README.md)를 참고한다. 이전 날짜별 시험 기록과 현재 구조 시험 결과를 구분한다.

## MISSION-B52-QUALITY-FOLLOWUP-20261216

저장소 자체 평가의 6개 보완 사항을 승인 범위 안에서 개선했다. [후속 품질 검증 기록](evidence/quality-followup.md) · [확장 실측](design/algorithm-design.md#후속-성능메모리-확대-실측) · [발표 리허설](presentation/final-rehearsal.md). 공식 미션과 평가 원문, 13장 교안·실습 및 기존 KP01–KP10 완료 상태를 유지한다.

## FP01–FP10 최종 평가 준비

[최종 준비 검증 기록](evidence/final-preparation.md) 및 [독립 검증 지시문](evaluation/independent-verification.md)을 기준으로 관리한다. 기존 제품 변경 없음, 후보 36/36 PASS. 사용자 직접 발표와 별도 모델 독립 검증은 NOT_VERIFIED. 원격 후보 시험 및 병합은 실제 PR 근거 확인 후 기록한다.

## E11·E18·E19 평가 설명 집중 보완 (2026-12-17 KST)

- 기준: `main`의 `4724a92c8878f29981431549222012edb54650ec` 소스 및 공식 미션·평가 원문. 제품 기능·평가 문항·목차는 변경하지 않았다. E11은 현재 실제 구현의 문서 문자열과 주석 근거, E18·E19는 가정된 요구사항 변경에 대한 설계이며 제품 기능으로 적용하지 않았다.
- [E11 주석 작성 기준](evaluation/EVALUATION_GUIDE.md#b5-2-e11) · [E18 부모 방향 PATH](evaluation/EVALUATION_GUIDE.md#b5-2-e18) · [E19 작성자 우선 위상 정렬](evaluation/EVALUATION_GUIDE.md#b5-2-e19)에서 입문자용 비교 그림, 실제 함수/변경 지점, 참조 코드, 복잡도, 따라하기 및 발표 답변을 제공한다. `answers.md`, `quick-review.md`에서 상세 항목으로 연결한다.
- 격리된 클라우드 작업 디렉터리에 기준 커밋의 제품/시험 파일을 가져와 Python 3.12.16에서 `python3 -B -m unittest -v` 실행: 기존 36/36 PASS. 같은 환경에서 문서에 제시한 두 참조 함수를 별도 실행했다(제품에는 병합하지 않음).

| 확인 | 실제 결과 | 범위 |
|---|---|---|
| E11 주요 클래스·함수 `.__doc__` | 11/11 존재 확인 | 내용 품질은 수동 소스 대조; 자동 주석 채점 아님 |
| E18 부모 전용 PATH | 25,600/25,600 일치 | 5개 노드(고정 생성 순서) 1,024개 DAG × 모든 25개 출발·도착 쌍을 단순 경로 완전 열거와 대조; 없는 ID·단절·동일 노드·다중 부모 포함 별도 경계 확인 |
| E19 작성자 우선 위상 정렬 | 1,024/1,024 일치 | 동일 DAG에 대해 가능한 위상 순서 완전 열거 후 (작성자, 등록 순번) 우선순위 최소 순서와 대조; 빈 입력 및 순환 오류 별도 확인 |

- 별도 참조 함수 시험은 평가 설명의 정확성을 위한 검증이다. 새 제품 요구사항 구현, 별도 모델 독립 검증, 학습자 직접 재현 및 공식 채점은 NOT_VERIFIED이다.
