"""Mini Git 명령 해석, 입력 검증, 결과 출력 및 반복 입력을 담당한다."""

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
    return '\n'.join(
        f'commit {node.hash} ({node.author}, {node.timestamp.isoformat()})\n'
        f'{node.message}'
        for node in nodes
    )


class MiniGit:
    """명령줄 인터페이스(CLI) 한 세션의 입력 검증과 명령 실행을 담당한다."""

    # 한 세션은 저장소 객체를 하나 관리한다. INIT 전에는 저장소가 없다.
    def __init__(self) -> None:
        """저장소가 아직 없는 명령 세션을 생성한다."""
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
        # 입력 검증이 성공해야 저장소 상태를 변경할 수 있다.
        if not self._valid_args(cmd, args):
            return 'Invalid args'
        if cmd == 'INIT':
            return self._initialize(args[0])
        if self.repo is None:
            return 'Repository not initialized'
        return self._execute_command(self.repo, cmd, args)

    @staticmethod
    def _valid_args(cmd: str, args: list[str]) -> bool:
        """등록된 명령의 인자 개수, 공백, 옵션을 검사한다."""
        if len(args) not in ARG_COUNTS[cmd]:
            return False
        if any(not arg.strip() for arg in args):
            return False
        if cmd == 'LOG':
            return not args or args[0] in SORT_KEYS
        if cmd == 'SEARCH':
            query = args[0]
            # --author 옵션에 이름이 없으면 오류로 처리한다.
            if query == '--author':
                return False
            if query.startswith(AUTHOR_OPTION):
                return bool(query[len(AUTHOR_OPTION):].strip())
        return True

    def _initialize(self, author: str) -> str:
        """저장소를 초기화하되 재초기화 때 ID 순번은 유지한다."""
        if self.repo is None:
            self.repo = Repository(author)
        else:
            self.repo.reset(author)
        return (
            'Initialized repository.\nCurrent branch: main\n'
            f'Current user: {self.repo.author}'
        )

    def _execute_command(
        self, repo: Repository, cmd: str, args: list[str]
    ) -> str:
        """검증된 명령을 저장소 또는 그래프 기능으로 전달한다."""
        # 브랜치는 커밋을 가리키는 이름이며 생성과 전환은 별개이다.
        if cmd == 'BRANCH':
            return self._change_branch(repo.branch, args[0], 'Created')
        if cmd == 'SWITCH':
            return self._change_branch(repo.switch, args[0], 'Switched to')
        # 새 커밋은 현재 브랜치의 마지막 위치에 연결된다.
        if cmd == 'COMMIT':
            node = repo.commit(args[0])
            return f'[{repo.head} {node.hash}] {node.message}'
        if cmd == 'LOG':
            return self._log(repo, args)
        if cmd == 'SEARCH':
            return self._search(repo, args[0])
        return self._walk_graph(repo, cmd, args)

    @staticmethod
    def _change_branch(
        action: Callable[[str], None], name: str, verb: str
    ) -> str:
        """브랜치 명령의 공통 오류 처리와 결과 출력을 수행한다."""
        try:
            action(name)
        except ValueError as error:
            return str(error)
        return f'{verb} branch: {name}'

    @staticmethod
    def _log(repo: Repository, args: list[str]) -> str:
        """기본은 부모 우선, 옵션은 지정 기준의 안정 정렬로 출력한다."""
        # 옵션이 있을 때는 부모 순서를 별도로 보장하지 않는다.
        if args:
            nodes = merge_sort(
                list(repo.commits.values()), SORT_KEYS[args[0]]
            )
        else:
            nodes = parent_first(repo.commits)
        return format_log(nodes)

    @staticmethod
    def _walk_graph(repo: Repository, cmd: str, args: list[str]) -> str:
        """PATH 또는 ANCESTORS의 결과와 미등록 ID 오류를 표현한다."""
        # PATH는 양방향 최단 경로, ANCESTORS는 부모 방향 탐색이다.
        try:
            if cmd == 'PATH':
                result = shortest_path(repo.commits, *args)
                return 'No path' if result is None else 'Path: ' + result
            result = ancestors(repo.commits, args[0])
            return '\n'.join(result) or '(no ancestors)'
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
        return '\n'.join(
            [f'Found {len(nodes)} commits:']
            + [f'{node.hash}: {node.message}' for node in nodes]
        )


def repl(
    git: MiniGit | None = None,
    reader: Callable[[str], str] = input,
    writer: Callable[[str], None] = print,
) -> None:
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
