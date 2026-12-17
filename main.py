"""기존 실행 및 import 호환 진입점. 실제 구현: src/mini_git/cli.py."""
from src.mini_git.cli import (
    ARG_COUNTS,
    SORT_KEYS,
    AUTHOR_OPTION,
    MiniGit,
    format_log,
    repl,
)

if __name__ == '__main__':
    repl()
