# shlex는 따옴표로 묶인 문자열을 한 인자로 처리하는 표준 도구이다.
# 예: COMMIT "Add login" -> ["COMMIT", "Add login"]
import shlex
from typing import Callable, Iterable

from .graph import ancestors, parent_first, shortest_path
from .repository import Commit, Repository
from .sorting import merge_sort


# 명령별로 허용되는 인자 개수를 미리 정의한다. LOG만 0개 또는 1개를 받는다.
# 예: PATH에는 출발 커밋 ID와 도착 커밋 ID, 총 2개가 필요하다.
ARG_COUNTS = {
    'INIT': (1,), 'BRANCH': (1,), 'SWITCH': (1,), 'COMMIT': (1,),
    'LOG': (0, 1), 'PATH': (2,), 'ANCESTORS': (1,), 'SEARCH': (1,),
}
# 정렬 옵션을 커밋에서 비교할 값(정렬 키, Sort Key)을 꺼내는 함수와 연결한다.
# lambda는 짧은 익명 함수로, 여기서는 날짜나 작성자만 반환한다.
SORT_KEYS = {
    '--sort-by=date': lambda node: node.timestamp,
    '--sort-by=author': lambda node: node.author,
}
# SEARCH --author=Alice처럼 옵션으로 시작하면 작성자 검색이다.
AUTHOR_OPTION = '--author='


def format_log(nodes: Iterable[Commit]) -> str:
    """입력 순서대로 커밋 ID, 작성자, 시간, 메시지를 출력 문자열로 만든다."""
    # 각 커밋을 두 줄(기본 정보, 메시지)로 만들고 줄바꿈으로 연결한다.
    return '\n'.join(f'commit {node.hash} ({node.author}, {node.timestamp.isoformat()})\n'
                     f'{node.message}' for node in nodes)


class MiniGit:
    """명령줄 인터페이스(CLI) 한 세션의 입력 검증과 명령 실행을 담당한다."""

    # 한 세션은 저장소 객체를 하나 관리한다. INIT 전에는 저장소가 없다.
    def __init__(self) -> None:
        self.repo: Repository | None = None

    def execute(self, line: str) -> str:
        """입력 한 줄을 해석하여 결과 또는 정해진 오류 메시지를 반환한다.

        입력 검증을 먼저 수행한 후 저장소 상태를 변경한다.
        """
        # 1. 사용자가 입력한 한 줄을 명령과 인자로 나눈다.
        # 닫히지 않은 따옴표 같은 잘못된 입력은 ValueError로 처리한다.
        try:
            parts = shlex.split(line)
        except ValueError:
            return 'Invalid args'
        if not parts:
            return 'Invalid args'

        # 첫 번째 항목은 명령어(cmd), 나머지는 인자 목록(args)이다.
        # 명령어만 대문자로 바꾸고 인자(작성자·브랜치·메시지)는 보존한다.
        cmd, *args = parts
        cmd = cmd.upper()
        if cmd not in ARG_COUNTS:
            return 'Unknown command: ' + cmd
        # 2. 개수, 공백 인자, 옵션을 검사한 후에만 상태 변경 명령을 실행한다.
        if len(args) not in ARG_COUNTS[cmd] or any(not arg.strip() for arg in args):
            return 'Invalid args'
        if cmd == 'LOG' and args and args[0] not in SORT_KEYS:
            return 'Invalid args'
        # --author 옵션에 이름이 비어 있다면 검색하지 않고 오류를 반환한다.
        if cmd == 'SEARCH':
            query = args[0]
            if query == '--author' or (query.startswith(AUTHOR_OPTION)
                                      and not query[len(AUTHOR_OPTION):].strip()):
                return 'Invalid args'
        # 초기화는 기존 이력을 비우지만 세션 내 ID 중복 방지 규칙은 유지한다.
        # 3. INIT은 처음에는 Repository를 만들고 이후에는 기존 객체를 초기화한다.
        # 재초기화 때도 커밋 ID 발급 카운터는 유지된다.
        if cmd == 'INIT':
            if self.repo is None:
                self.repo = Repository(args[0])
            else:
                self.repo.reset(args[0])
            return f'Initialized repository.\nCurrent branch: main\nCurrent user: {self.repo.author}'
        if self.repo is None:
            return 'Repository not initialized'

        # 4. 검증을 마친 명령을 실제 기능을 가진 저장소/그래프 모듈로 전달한다.
        # CLI는 입력과 출력, Repository는 상태 관리에 집중하도록 책임을 나눈다.
        repo = self.repo
        # 브랜치(Branch)는 특정 커밋을 가리키는 이름이다. 생성과 전환은 별개이다.
        if cmd == 'BRANCH':
            try:
                repo.branch(args[0])
            except ValueError as error:
                return str(error)
            return 'Created branch: ' + args[0]
        # SWITCH는 현재 브랜치(HEAD)를 바꾼다. 커밋 데이터 자체는 이동하지 않는다.
        if cmd == 'SWITCH':
            try:
                repo.switch(args[0])
            except ValueError as error:
                return str(error)
            return 'Switched to branch: ' + args[0]
        # COMMIT은 현재 브랜치 끝에 새 커밋을 연결하고 그 ID를 화면에 보여 준다.
        if cmd == 'COMMIT':
            node = repo.commit(args[0])
            return f'[{repo.head} {node.hash}] {node.message}'
        if cmd == 'LOG':
            # 기본 로그와 기준별 정렬 로그는 서로 다른 요구사항이다.
            # 옵션 없음: 부모를 자식보다 먼저 출력하는 위상 정렬(Topological Sort).
            # 옵션 있음: 날짜/작성자 기준의 병합 정렬. 부모 우선은 별도 보장하지 않는다.
            if args:
                return format_log(merge_sort(list(repo.commits.values()), SORT_KEYS[args[0]]))
            return format_log(parent_first(repo.commits))
        if cmd == 'SEARCH':
            return self._search(repo, args[0])
        # PATH는 양방향 연결의 최단 경로, ANCESTORS는 부모 방향의 모든 조상을 찾는다.
        # 존재하지 않는 커밋 ID는 그래프 함수에서 KeyError로 알려 준다.
        try:
            if cmd == 'PATH':
                result = shortest_path(repo.commits, *args)
                return 'No path' if result is None else 'Path: ' + result
            return '\n'.join(ancestors(repo.commits, args[0])) or '(no ancestors)'
        except KeyError as error:
            return 'Unknown commit: ' + error.args[0]

    def _search(self, repo: Repository, query: str) -> str:
        """작성자 옵션이나 키워드로 조회하여 검색 결과 문자열을 반환한다."""
        # 접두어 --author=를 제외한 이름만 작성자 색인으로 전달한다.
        # 그 외에는 메시지의 키워드/연속 단어 구문을 검색한다.
        if query.startswith(AUTHOR_OPTION):
            nodes = repo.search_author(query[len(AUTHOR_OPTION):])
        else:
            nodes = repo.search_keyword(query)
        # 결과가 비어 있는 경우와 ID·메시지를 보여 주는 경우를 구분한다.
        if not nodes:
            return 'Found 0 commits'
        return '\n'.join([f'Found {len(nodes)} commits:']
                         + [f'{node.hash}: {node.message}' for node in nodes])


def repl(git: MiniGit | None = None, reader: Callable[[str], str] = input,
         writer: Callable[[str], None] = print) -> None:
    """반복 입력 실행(REPL): 종료 명령 또는 입력 종료까지 결과를 출력한다."""
    # 읽기-실행-출력 반복(REPL, Read-Eval-Print Loop).
    # reader와 writer를 인자로 받을 수 있어 키보드 없이도 시험할 수 있다.
    git = MiniGit() if git is None else git
    while True:
        try:
            line = reader('mini-git> ')
        except (EOFError, KeyboardInterrupt):
            break
        # 빈 줄은 건너뛰고 exit/quit는 반복문을 종료한다.
        if not line.strip():
            continue
        if line.strip().lower() in ('exit', 'quit'):
            break
        # 입력 검증과 실행은 execute에 맡기고 반환된 문자열만 출력한다.
        writer(git.execute(line))


# 이 모듈을 직접 실행할 때만 입력 반복을 시작한다. import할 때는 시작하지 않는다.
if __name__ == '__main__':
    repl()
