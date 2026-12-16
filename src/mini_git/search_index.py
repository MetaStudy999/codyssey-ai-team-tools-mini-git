from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .repository import Commit


class SearchIndex:
    """소문자 키워드와 정확한 작성자 이름을 커밋 ID에 연결하는 역색인.

    현재 단일 메모리 사전이며 단일 단어 조회는 평균 O(1+k)이다
    (k=결과 수). 큰 입력에서는 흔한 단어의 포스팅 목록, 구문 교집합
    탐색 및 색인 메모리가 병목이다. 향후 안정 해시로 keyword/author
    키를 여러 색인 파티션에 분산(샤딩)할 수 있다. 빈번한 키는 ID
    범위별 추가 분할이 필요하며 결과의 등록 순서와 구문 검색 의미,
    INIT·커밋 갱신 일관성을 보존해야 한다. 분산은 미구현 설계이다.
    """

    def __init__(self) -> None:
        self._by_author: dict[str, list[str]] = {}
        self._by_keyword: dict[str, dict[str, tuple[str, ...]]] = {}

    def add(self, commit: "Commit") -> None:
        """중복 단어는 한 번만 등록하고 구문 검색을 위해 단어 순서를 보존한다."""
        words = tuple(commit.message.lower().split())
        self._by_author.setdefault(commit.author, []).append(commit.hash)
        for word in set(words):
            self._by_keyword.setdefault(word, {})[commit.hash] = words

    def author_ids(self, author: str) -> tuple[str, ...]:
        """작성자와 일치하는 커밋 ID를 변경할 수 없는 튜플로 반환한다."""
        return tuple(self._by_author.get(author, ()))

    def keyword_ids(self, query: str) -> tuple[str, ...]:
        """단일 단어는 직접 조회하고 구문은 후보 커밋에서만 순서를 비교한다."""
        words = tuple(query.lower().split())
        if not words:
            return ()
        postings = [self._by_keyword.get(word, {}) for word in set(words)]
        # 가장 작은 후보 집합부터 확인하여 불필요한 비교를 줄인다.
        candidates = min(postings, key=len)
        if len(words) == 1:
            return tuple(candidates)
        return tuple(commit_hash for commit_hash, message in candidates.items()
                if all(commit_hash in posting for posting in postings)
                and any(message[i:i + len(words)] == words
                        for i in range(len(message) - len(words) + 1)))
