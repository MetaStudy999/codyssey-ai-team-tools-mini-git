import shlex

from graph import ancestors, parent_first, shortest_path
from repository import Repository
from sorting import merge_sort


ARG_COUNTS = {
    'INIT': (1,), 'BRANCH': (1,), 'SWITCH': (1,), 'COMMIT': (1,),
    'LOG': (0, 1), 'PATH': (2,), 'ANCESTORS': (1,), 'SEARCH': (1,),
}
SORT_KEYS = {
    '--sort-by=date': lambda node: node.timestamp,
    '--sort-by=author': lambda node: node.author,
}
AUTHOR_OPTION = '--author='


def format_log(nodes):
    """Format the four required log fields in the order supplied."""
    return '\n'.join(f'commit {node.hash} ({node.author}, {node.timestamp.isoformat()})\n'
                     f'{node.message}' for node in nodes)


class MiniGit:
    """Parse and dispatch commands for one in-memory CLI session."""

    def __init__(self):
        self.repo = None

    def execute(self, line):
        """Execute a command line and return the result or the CLI error text."""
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
            if args:
                return format_log(merge_sort(list(repo.commits.values()), SORT_KEYS[args[0]]))
            return format_log(parent_first(repo.commits))
        if cmd == 'SEARCH':
            return self._search(args[0])
        try:
            if cmd == 'PATH':
                result = shortest_path(repo.commits, *args)
                return 'No path' if result is None else 'Path: ' + result
            return '\n'.join(ancestors(repo.commits, args[0])) or '(no ancestors)'
        except KeyError as error:
            return 'Unknown commit: ' + error.args[0]

    def _search(self, query):
        if query.startswith(AUTHOR_OPTION):
            nodes = self.repo.search_author(query[len(AUTHOR_OPTION):])
        else:
            nodes = self.repo.search_keyword(query)
        if not nodes:
            return 'Found 0 commits'
        return '\n'.join([f'Found {len(nodes)} commits:']
                         + [f'{node.hash}: {node.message}' for node in nodes])


def repl(git=None, reader=input, writer=print):
    """Prompt until exit, quit, or end of input."""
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
