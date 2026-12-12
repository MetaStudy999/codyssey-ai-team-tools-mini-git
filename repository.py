from dataclasses import dataclass
from datetime import datetime, timezone
from types import MappingProxyType

from search_index import SearchIndex


@dataclass(frozen=True)
class Commit:
    """Immutable commit metadata with zero or more parent IDs."""

    hash: str
    message: str
    author: str
    timestamp: datetime
    parents: tuple[str, ...]


class Repository:
    """Own commit nodes, branch tips, the active branch, and search indexes."""

    def __init__(self, author):
        self._counter = 0
        self.reset(author)

    def reset(self, author):
        """Initialize a new history while preserving ID uniqueness in this session."""
        self._commits = {}
        self.branches = {'main': None}
        self.head = 'main'
        self.author = author
        self._index = SearchIndex()

    @property
    def commits(self):
        """Expose the shared graph to traversal functions as a read-only mapping."""
        return MappingProxyType(self._commits)

    def _next_hash(self):
        """Generate an unused counter-based ID."""
        while True:
            self._counter += 1
            candidate = f'c{self._counter:06d}'
            if candidate not in self._commits:
                return candidate

    def get(self, commit_hash):
        """Look up a node by ID or raise KeyError."""
        return self._commits[commit_hash]

    def add_commit(self, message, parents=(), timestamp=None):
        """Store and index a node whose parents are already in the graph."""
        parent_ids = tuple(parents)
        if len(set(parent_ids)) != len(parent_ids):
            raise ValueError('duplicate parent')
        for parent in parent_ids:
            if parent not in self._commits:
                raise ValueError('unknown parent: ' + parent)
        moment = datetime.now(timezone.utc) if timestamp is None else timestamp
        if moment.tzinfo is None or moment.utcoffset() is None:
            raise ValueError('timezone-aware timestamp required')
        node = Commit(self._next_hash(), message, self.author,
                      moment.astimezone(timezone.utc), parent_ids)
        self._index.add(node)
        self._commits[node.hash] = node
        return node

    def branch(self, name):
        """Copy the current tip into a new branch without moving HEAD."""
        if name in self.branches:
            raise ValueError('Branch already exists: ' + name)
        self.branches[name] = self.branches[self.head]

    def switch(self, name):
        """Move HEAD to an existing branch."""
        if name not in self.branches:
            raise ValueError('Unknown branch: ' + name)
        self.head = name

    def commit(self, message):
        """Add a commit on the active branch and advance only its tip."""
        tip = self.branches[self.head]
        node = self.add_commit(message, () if tip is None else (tip,))
        self.branches[self.head] = node.hash
        return node

    def search_keyword(self, query):
        """Return matching nodes in commit insertion order."""
        return [self.get(commit_hash) for commit_hash in self._index.keyword_ids(query)]

    def search_author(self, author):
        """Retrieve only commits indexed under this exact author name."""
        return [self.get(commit_hash) for commit_hash in self._index.author_ids(author)]

    def __len__(self):
        return len(self._commits)
