class SearchIndex:
    """Map normalized message tokens and exact author names to commit IDs."""

    def __init__(self):
        self._by_author = {}
        self._by_keyword = {}

    def add(self, commit):
        """Index each token only once per commit and keep word order for phrases."""
        words = tuple(commit.message.lower().split())
        self._by_author.setdefault(commit.author, []).append(commit.hash)
        for word in set(words):
            self._by_keyword.setdefault(word, {})[commit.hash] = words

    def author_ids(self, author):
        return self._by_author.get(author, ())

    def keyword_ids(self, query):
        """Look up single tokens directly or check phrases only among candidates."""
        words = tuple(query.lower().split())
        if not words:
            return ()
        postings = [self._by_keyword.get(word, {}) for word in set(words)]
        candidates = min(postings, key=len)
        if len(words) == 1:
            return candidates
        return [commit_hash for commit_hash, message in candidates.items()
                if all(commit_hash in posting for posting in postings)
                and any(message[i:i + len(words)] == words
                        for i in range(len(message) - len(words) + 1))]
