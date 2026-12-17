"""작성자 및 메시지 키워드의 역색인과 구문 검색을 구현한다."""

from typing import TYPE_CHECKING

# 타입 검사(Type Checking)에만 Commit 이름이 필요하다. 실행 중 서로를 import하는
# 순환 참조를 피하도록 이 조건문 안에서만 Commit을 불러온다.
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
        """작성자와 키워드별 빈 색인을 생성한다."""
        # 작성자 -> 커밋 ID 목록. 예: Alice -> [c000001, c000003].
        self._by_author: dict[str, list[str]] = {}
        # 단어 -> {커밋 ID: 전체 메시지 단어 튜플}.
        # 예: login -> {c000001: ("add", "login")}. 단어 순서도 저장해 구문을 찾는다.
        self._by_keyword: dict[str, dict[str, tuple[str, ...]]] = {}

    def add(self, commit: "Commit") -> None:
        """중복 단어는 한 번만 등록하고 구문 검색을 위해 단어 순서를 보존한다."""
        # 메시지를 소문자로 통일하고 공백을 기준으로 나눈다(대소문자 무시 검색).
        words = tuple(commit.message.lower().split())
        # setdefault는 작성자가 없으면 빈 목록을 만들고, 있으면 기존 목록을 반환한다.
        # 해당 작성자의 목록 끝에 이번 커밋 ID를 등록한다.
        self._by_author.setdefault(commit.author, []).append(commit.hash)
        # 같은 커밋 메시지에 동일 단어가 여러 번 나와도 색인에는 한 번만 등록한다.
        for word in set(words):
            self._by_keyword.setdefault(word, {})[commit.hash] = words

    def author_ids(self, author: str) -> tuple[str, ...]:
        """작성자와 일치하는 커밋 ID를 변경할 수 없는 튜플로 반환한다."""
        # 작성자 이름은 대소문자를 포함해 그대로 비교한다. 없으면 빈 튜플이다.
        return tuple(self._by_author.get(author, ()))

    def keyword_ids(self, query: str) -> tuple[str, ...]:
        """단일 단어는 직접 조회하고 구문은 후보 커밋에서만 순서를 비교한다."""
        # 커밋 등록 때와 같은 규칙으로 검색어도 소문자 단어로 나눈다.
        words = tuple(query.lower().split())
        if not words:
            return ()
        # 포스팅(Posting)은 특정 단어가 등장한 커밋들의 목록 역할을 한다.
        # 여러 단어라면 각 단어에 대한 색인을 가져온다.
        postings = [self._by_keyword.get(word, {}) for word in set(words)]
        # 가장 작은 후보 집합부터 확인하여 불필요한 비교를 줄인다.
        candidates = min(postings, key=len)
        # 단어 하나라면 이미 해당 단어가 있는 커밋 ID를 얻었으므로 바로 반환한다.
        if len(words) == 1:
            return tuple(candidates)
        # 여러 단어는 모든 단어가 존재하는지(all), 메시지 안에서 같은 순서로
        # 연속해서 등장하는지(any와 슬라이싱)를 확인한다.
        # 예: "add login"은 "add login page"에는 있지만 "login add"에는 없다.
        return tuple(
            commit_hash
            for commit_hash, message in candidates.items()
            if all(commit_hash in posting for posting in postings)
            and _contains_phrase(message, words)
        )


def _contains_phrase(
    message: tuple[str, ...], words: tuple[str, ...]
) -> bool:
    """메시지에 검색 단어들이 같은 순서로 연속 등장하는지 확인한다."""
    width = len(words)
    return any(
        message[i:i + width] == words
        for i in range(len(message) - width + 1)
    )
