"""커밋 데이터와 저장소 상태 및 검색 색인의 일관성을 관리한다."""

from dataclasses import dataclass
from datetime import datetime, timezone
from types import MappingProxyType
from typing import Iterable, Mapping

from .search_index import SearchIndex


# 데이터 클래스(Data Class)는 필드로 객체 구조를 선언한다.
# frozen=True는 생성한 Commit의 필드를 일반 대입으로 변경하지 못하게 한다.
@dataclass(frozen=True)
class Commit:
    """변경 불가능한 커밋 정보: 부모 커밋 ID는 0개 이상이다.

    frozen dataclass와 부모 ID 튜플로 생성 이력·부모 관계를 보호한다.
    일반 저장소 API에서는 새 커밋만 추가하고 브랜치 끝 참조를 이동한다.
    메모리 초기화(INIT) 또는 암호학적 변조 방지까지 뜻하지 않는다.
    """

    # hash는 커밋을 구별하는 ID(예: c000001), message는 작업 설명이다.
    # author는 작성자, timestamp는 생성 시각, parents는 이전 커밋 ID 목록이다.
    hash: str
    message: str
    author: str
    timestamp: datetime
    parents: tuple[str, ...]


class Repository:
    """커밋·브랜치 끝·현재 브랜치(HEAD)·작성자·역색인의 상태를 관리한다."""

    # 객체가 처음 생성될 때만 카운터를 0으로 설정한다.
    def __init__(self, author: str) -> None:
        """작성자와 세션 내 ID 카운터를 초기화한다."""
        self._counter = 0
        self.reset(author)

    def reset(self, author: str) -> None:
        """이력을 초기화한다. 세션의 ID 카운터는 그대로 유지한다.

        같은 세션의 INIT 후에도 기존 발급 순번을 재사용하지 않는다.
        새 세션에서 같은 생성 순서라면 동일 ID를 재현할 수 있다.
        """
        # 커밋 ID -> Commit 객체를 저장하는 사전(Dictionary, 해시맵 역할).
        # 전체를 순회하지 않고 ID로 커밋을 평균 O(1)에 조회할 수 있다.
        self._commits: dict[str, Commit] = {}
        # 브랜치 이름 -> 마지막 커밋 ID를 저장한다.
        # 최초 main은 아직 커밋이 없으므로 None이다.
        self._branches: dict[str, str | None] = {'main': None}
        # HEAD는 현재 작업 중인 브랜치의 이름이지 커밋 ID가 아니다.
        self._head = 'main'
        self.author = author
        # 검색용 역색인도 새로 만들어 이전 이력의 검색 결과가 남지 않게 한다.
        self._index = SearchIndex()

    @property
    def commits(self) -> Mapping[str, Commit]:
        """탐색 함수에 읽기 전용 커밋 사전을 제공한다."""
        # 원본 사전을 복사하지 않고 읽기 전용 창으로 제공한다.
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
        """세션 내 사용하지 않은 순번 기반 ID를 생성한다(암호학적 해시 아님).

        카운터 기반은 동일한 새 세션·생성 순서에서 ID 재현이 가능하여
        고정 기대값 시험과 디버깅이 쉽다. 난수 기반은 보통 ID가 달라
        실제 반환 ID로 검증하거나 시험에 고정 시드·결정적 생성기를
        주입해야 한다. 난수 기반이라면 세션 전체 발급 ID의 중복 검사와
        제한된 재시도 정책, 충돌 시험이 필요하다(INIT 후에도 발급 기록 유지).
        현재는 난수 방식을 구현하지 않으며 전체 메타데이터 재현에는
        시각 등 입력값도 고정해야 한다.
        """
        # 1부터 순번을 올려 c000001, c000002처럼 최소 6자리 ID를 만든다.
        # 숫자 카운터를 이용하므로 실제 내용 기반 암호학적 해시와 다르다.
        while True:
            self._counter += 1
            candidate = f'c{self._counter:06d}'
            # 이미 등록된 ID와 같다면 다음 순번을 시도한다.
            if candidate not in self._commits:
                return candidate

    def get(self, commit_hash: str) -> Commit:
        """ID로 커밋을 조회한다. 없으면 KeyError가 발생한다."""
        return self._commits[commit_hash]

    def add_commit(
        self,
        message: str,
        parents: Iterable[str] = (),
        timestamp: datetime | None = None,
    ) -> Commit:
        """기존 부모를 참조하는 커밋을 생성하고 검색 색인에 등록한다.

        부모 중복·존재 여부와 시간대 정보를 검증한 후에만 저장한다.
        기존 커밋만 부모로 허용하며 이미 등록한 부모 관계를 수정하지 않아
        방향성 비순환 그래프(DAG)가 된다. 자식에서 부모로 따라갈 때
        생성 순서가 항상 이전으로 줄어들어 사이클이 불가능하다.
        """
        # 부모 목록을 불변 튜플로 변환한다. 첫 커밋은 (), 이후 일반 커밋은
        # 직전 커밋을 부모로 가진다. 이 메서드는 여러 부모도 받을 수 있다.
        parent_ids = tuple(parents)
        # 집합(Set)은 중복 원소를 제거하므로 두 길이가 다르면 부모가 중복된 것이다.
        if len(set(parent_ids)) != len(parent_ids):
            raise ValueError('duplicate parent')
        # 반드시 먼저 저장된 부모만 허용한다. 미래·미등록 커밋을 부모로 삼을 수 없다.
        for parent in parent_ids:
            if parent not in self._commits:
                raise ValueError('unknown parent: ' + parent)
        # 별도 시각을 전달하지 않으면 협정 세계시(UTC) 기준 현재 시각을 사용한다.
        # 시간대가 없는 시각은 비교·정렬이 모호하므로 허용하지 않는다.
        moment = datetime.now(timezone.utc) if timestamp is None else timestamp
        if moment.tzinfo is None or moment.utcoffset() is None:
            raise ValueError('timezone-aware timestamp required')
        # 검증 후 불변 커밋 객체를 생성한다. DAG는 방향성 비순환 그래프로,
        # 각 커밋이 이미 존재하는 부모를 참조하므로 자기 자신으로 돌아올 수 없다.
        node = Commit(
            self._next_hash(), message, self.author,
            moment.astimezone(timezone.utc), parent_ids,
        )
        # 입력 검증이 끝난 커밋만 색인과 저장소에 등록한다.
        # 메시지/작성자 색인과 커밋 사전을 함께 갱신한다.
        self._index.add(node)
        self._commits[node.hash] = node
        return node

    def branch(self, name: str) -> None:
        """현재 브랜치의 끝 커밋을 새 브랜치에 복사한다. HEAD는 이동하지 않는다."""
        if name in self._branches:
            raise ValueError('Branch already exists: ' + name)
        # 커밋을 복제하지 않고 현재 브랜치 끝 ID만 복사하므로 가볍다.
        # 예: main -> c000001이면 feature도 처음에는 c000001을 가리킨다.
        self._branches[name] = self._branches[self._head]

    def switch(self, name: str) -> None:
        """존재하는 브랜치로 HEAD를 이동한다."""
        if name not in self._branches:
            raise ValueError('Unknown branch: ' + name)
        # 현재 작업 브랜치 이름만 변경한다. 기존 브랜치들의 끝 ID는 그대로다.
        self._head = name

    def commit(self, message: str) -> Commit:
        """현재 브랜치에 커밋을 추가하고 해당 브랜치의 끝만 이동한다."""
        # 현재 브랜치의 마지막 커밋(tip)을 읽는다. 없다면 첫 커밋이다.
        tip = self._branches[self._head]
        node = self.add_commit(message, () if tip is None else (tip,))
        # 새 커밋을 연결한 현재 브랜치의 끝만 이동한다. 다른 브랜치는 유지된다.
        self._branches[self._head] = node.hash
        return node

    def search_keyword(self, query: str) -> list[Commit]:
        """역색인에서 일치하는 커밋 ID를 조회하여 등록 순서대로 반환한다."""
        # 역색인(Inverted Index)에서 ID 목록을 찾은 뒤 실제 커밋 객체를 조회한다.
        commit_ids = self._index.keyword_ids(query)
        return [self.get(commit_hash) for commit_hash in commit_ids]

    def search_author(self, author: str) -> list[Commit]:
        """작성자 이름과 정확히 일치하는 커밋만 반환한다."""
        commit_ids = self._index.author_ids(author)
        return [self.get(commit_hash) for commit_hash in commit_ids]

    # len(repo)를 호출하면 등록된 전체 커밋 수를 반환한다.
    def __len__(self) -> int:
        """현재 저장소에 등록된 커밋의 개수를 반환한다."""
        return len(self._commits)
