from dataclasses import dataclass
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Iterable, Mapping

from .search_index import SearchIndex


@dataclass(frozen=True)
class Commit:
    """변경 불가능한 커밋 정보: 부모 커밋 ID는 0개 이상이다."""

    hash: str
    message: str
    author: str
    timestamp: datetime
    parents: tuple[str, ...]


class Repository:
    """커밋·브랜치 끝·현재 브랜치(HEAD)·작성자·역색인의 상태를 관리한다."""

    def __init__(self, author: str) -> None:
        self._counter = 0
        self.reset(author)

    def reset(self, author: str) -> None:
        """이력을 초기화한다. 세션의 ID 카운터는 그대로 유지한다."""
        self._commits: dict[str, Commit] = {}
        self._branches: dict[str, str | None] = {'main': None}
        self._head = 'main'
        self.author = author
        self._index = SearchIndex()

    @property
    def commits(self) -> Mapping[str, Commit]:
        """탐색 함수에 읽기 전용 커밋 사전을 제공한다."""
        return MappingProxyType(self._commits)

    @property
    def branches(self) -> Mapping[str, str | None]:
        """브랜치별 끝 커밋을 읽기 전용으로 조회한다."""
        return MappingProxyType(self._branches)

    @property
    def head(self) -> str:
        """현재 브랜치 이름을 조회한다. 변경은 switch()로만 한다."""
        return self._head

    def _next_hash(self) -> str:
        """세션 내 사용하지 않은 순번 기반 ID를 생성한다(암호학적 해시 아님)."""
        while True:
            self._counter += 1
            candidate = f'c{self._counter:06d}'
            if candidate not in self._commits:
                return candidate

    def get(self, commit_hash: str) -> Commit:
        """ID로 커밋을 조회한다. 없으면 KeyError가 발생한다."""
        return self._commits[commit_hash]

    def add_commit(self, message: str, parents: Iterable[str] = (),
                   timestamp: datetime | None = None) -> Commit:
        """기존 부모를 참조하는 커밋을 생성하고 검색 색인에 등록한다.

        부모 중복·존재 여부와 시간대 정보를 검증한 후에만 저장한다.
        """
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
        # 입력 검증이 끝난 커밋만 색인과 저장소에 등록한다.
        self._index.add(node)
        self._commits[node.hash] = node
        return node

    def branch(self, name: str) -> None:
        """현재 브랜치의 끝 커밋을 새 브랜치에 복사한다. HEAD는 이동하지 않는다."""
        if name in self._branches:
            raise ValueError('Branch already exists: ' + name)
        self._branches[name] = self._branches[self._head]

    def switch(self, name: str) -> None:
        """존재하는 브랜치로 HEAD를 이동한다."""
        if name not in self._branches:
            raise ValueError('Unknown branch: ' + name)
        self._head = name

    def commit(self, message: str) -> Commit:
        """현재 브랜치에 커밋을 추가하고 해당 브랜치의 끝만 이동한다."""
        tip = self._branches[self._head]
        node = self.add_commit(message, () if tip is None else (tip,))
        self._branches[self._head] = node.hash
        return node

    def search_keyword(self, query: str) -> list[Commit]:
        """역색인에서 일치하는 커밋 ID를 조회하여 등록 순서대로 반환한다."""
        return [self.get(commit_hash) for commit_hash in self._index.keyword_ids(query)]

    def search_author(self, author: str) -> list[Commit]:
        """작성자 이름과 정확히 일치하는 커밋만 반환한다."""
        return [self.get(commit_hash) for commit_hash in self._index.author_ids(author)]

    def __len__(self) -> int:
        return len(self._commits)
