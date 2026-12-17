"""두 동일한 Mini Git 스냅샷의 CLI 결과와 상태를 비교한다."""
from datetime import datetime, timezone
import json
import random
import sys

sys.path.insert(0, sys.argv[1])
from src.mini_git import repository
from src.mini_git.cli import MiniGit


class FixedDateTime(datetime):
    @classmethod
    def now(cls, tz=None):
        return cls(2026, 12, 18, 0, 0, tzinfo=timezone.utc)


repository.datetime = FixedDateTime
rng = random.Random(52)
commands = (
    'INIT Alice', 'init "Bob Kim"', 'branch feature', 'branch other',
    'BRANCH main', 'SWITCH feature', 'SWITCH main', 'SWITCH missing',
    'COMMIT "login feature"', 'COMMIT "LOGIN login feature"',
    'COMMIT "feature login"', 'COMMIT " "', 'COMMIT "', 'COMMIT',
    'LOG', 'LOG --sort-by=date', 'LOG --sort-by=author', 'LOG --sort-by=bad',
    'SEARCH login', 'SEARCH "login feature"', 'SEARCH "login login"',
    'SEARCH --author=Alice', 'SEARCH "--author=Bob Kim"',
    'SEARCH --author=', 'SEARCH --author', 'SEARCH "--author= "',
    'SEARCH missing', '', '   ', 'UNKNOWN', 'PATH missing c000001',
    'PATH c000001 missing', 'ANCESTORS missing', 'PATH c000001 c000001',
    'PATH c000001 c000002', 'ANCESTORS c000002',
)
for i in range(100):
    git = MiniGit()
    for command in [*commands, *(rng.choice(commands) for _ in range(64))]:
        output = git.execute(command)
        repo = git.repo
        state = None
        if repo is not None:
            state = [
                repo.author, repo.head, dict(repo.branches),
                [(n.hash, n.message, n.author, n.timestamp.isoformat(),
                  n.parents) for n in repo.commits.values()],
                [n.hash for n in repo.search_keyword('login')],
                [n.hash for n in repo.search_author('Alice')],
            ]
        print(json.dumps([i, command, output, state], ensure_ascii=False))
