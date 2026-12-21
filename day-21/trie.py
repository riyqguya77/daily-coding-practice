"""Day 21: Trie (prefix tree) with insert, search, and prefix lookup."""


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True

    def _walk(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._walk(prefix) is not None

    def words_with_prefix(self, prefix):
        node = self._walk(prefix)
        if node is None:
            return []
        results = []

        def dfs(current, path):
            if current.is_end:
                results.append(path)
            for ch in sorted(current.children):
                dfs(current.children[ch], path + ch)

        dfs(node, prefix)
        return results


if __name__ == "__main__":
    trie = Trie()
    for word in ["apple", "app", "application", "banana", "band"]:
        trie.insert(word)

    print(trie.words_with_prefix("app"))

    assert trie.search("app") is True
    assert trie.search("appl") is False
    assert trie.search("banana") is True
    assert trie.search("ban") is False
    assert trie.starts_with("ban") is True
    assert trie.starts_with("cat") is False
    assert trie.words_with_prefix("app") == ["app", "apple", "application"]
    assert trie.words_with_prefix("ban") == ["banana", "band"]
    assert trie.words_with_prefix("z") == []
    print("all tests passed")
