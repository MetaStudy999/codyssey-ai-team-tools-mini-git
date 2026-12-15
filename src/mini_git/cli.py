import shlex
from typing import Callable, Iterable

from .graph import ancestors, parent_first, shortest_path
from .repository import Commit, Repository
from .sorting import merge_sort


ARG_COUNTS = {
    'INIT': (1,), 'BRANCH': (1,), 'SWITCH': (1,), 'COMMIT': (1,),
    'LOG': (0, 1), 'PATH': (2,), 'ANCESTORS': (1,), 'SEARCH': (1,),
}
SORT_KEYS = {
    '--sort-by=date': lambda node: node.timestamp,
    '--sort-by=author': lambda node: node.author,
}
AUTHOR_OPTION = '--author='


def format_log(nodes: Iterable[Commit]) -> str:
    """입력 순서대로 커밋 ID, 작성자, 시간, 메시지를 출력 문자열로 만든다."""
    return '\n'.join(f'commit {node.hash} ({node.author}, {node.timestamp.isoformat()})\n'
                     f'{node.message}' for node in nodes)


class MiniGit:
    """명령줄 인터페이스(CLI) 한 세션의 입력 검증과 명령 실행을 담당한다."""

    def __init__(self) -> None:
        self.repo: Repository | None = None

    def execute(self, line: str) -> str:
        """입력 한 줄을 해석하여 결과 또는 정해진 오류 메시지를 반환한다.

        입력 검증을 먼저 수행한 후 저장소 상태를 변경한다.
        """
        try:
            parts = shlex.split(line)
        except ValueError:
            return 'Invalid args'
        if not parts:
            return 'Invalid args'

        cmd, *args = parts
        cmd = cmd.upper()
        if cmd not in ARG_COUNTS:
            return 'Unknown command: ' + cmd
        if len(args) not in ARG_COUNTS[cmd] or any(not arg.strip() for arg in args):
            return 'Invalid args'
        if cmd == 'LOG' and args and args[0] not in SORT_KEYS:
            return 'Invalid args'
        if cmd == 'SEARCH':
            query = args[0]
            if query == '--author' or (query.startswith(AUTHOR_OPTION)
                                      and not query[len(AUTHOR_OPTION):].strip()):
                return 'Invalid args'
        # 초기화는 기존 이력을 비우지만 세션 내 ID 중복 방지 규칙은 유지한다.
        if cmd == 'INIT':
            if self.repo is None:
                self.repo = Repository(args[0])
            else:
                self.repo.reset(args[0])
            return f'Initialized repository.\nCurrent branch: main\nCurrent user: {self.repo.author}'
        if self.repo is None:
            return 'Repository not initialized'

        repo = self.repo
        if cmd == 'BRANCH':
            try:
                repo.branch(args[0])
            except ValueError as error:
                return str(error)
            return 'Created branch: ' + args[0]
        if cmd == 'SWITCH':
            try:
                repo.switch(args[0])
            except ValueError as error:
                return str(error)
            return 'Switched to branch: ' + args[0]
        if cmd == 'COMMIT':
            node = repo.commit(args[0])
            return f'[{repo.head} {node.hash}] {node.message}'
        if cmd == 'LOG':
            # 기본 로그와 기준별 정렬 로그는 서로 다른 요구사항이다.
            if args:
                return format_log(merge_sort(list(repo.commits.values()), SORT_KEYS[args[0]]))
            return format_log(parent_first(repo.commits))
        if cmd == 'SEARCH':
            return self._search(repo, args[0])
        try:
            if cmd == 'PATH':
                result = shortest_path(repo.commits, *args)
                return 'No path' if result is None else 'Path: ' + result
            return '\n'.join(ancestors(repo.commits, args[0])) or '(no ancestors)'
        except KeyError as error:
            return 'Unknown commit: ' + error.args[0]

    def _search(self, repo: Repository, query: str) -> str:
        """작성자 옵션이나 키워드로 조회하여 검색 결과 문자열을 반환한다."""
        if query.startswith(AUTHOR_OPTION):
            nodes = repo.search_author(query[len(AUTHOR_OPTION):])
        else:
            nodes = repo.search_keyword(query)
        if not nodes:
            return 'Found 0 commits'
        return '\n'.join([f'Found {len(nodes)} commits:']
                         + [f'{node.hash}: {node.message}' for node in nodes])


def repl(git: MiniGit | None = None, reader: Callable[[str], str] = input,
         writer: Callable[[str], None] = print) -> None:
    """반복 입력 실행(REPL): 종료 명령 또는 입력 종료까지 결과를 출력한다."""
    git = MiniGit() if git is None else git
    while True:
        try:
            line = reader('mini-git> ')
        except (EOFError, KeyboardInterrupt):
            break
        if not line.strip():
            continue
        if line.strip().lower() in ('exit', 'quit'):
            break
        writer(git.execute(line))


if __name__ == '__main__':
    repl()
