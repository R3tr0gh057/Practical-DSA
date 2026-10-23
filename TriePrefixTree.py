# Prefix tree (Trie) with prefix matching and autocomplete suggestions

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    # Insert a word into the Trie
    def insert(self, word):
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
        curr.is_end_of_word = True

    # Check if an exact word exists in the Trie
    def search(self, word):
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                return False
            curr = curr.children[ch]
        return curr.is_end_of_word

    # Check if any inserted word starts with the given prefix
    def starts_with(self, prefix):
        return self._find_node(prefix) is not None

    # Collect all words sharing a prefix
    def autocomplete(self, prefix):
        start_node = self._find_node(prefix)
        if not start_node:
            return []

        suggestions = []
        self._dfs_collect(start_node, list(prefix), suggestions)
        return suggestions

    # Walk down Trie for a given string and return terminal node or None
    def _find_node(self, text):
        curr = self.root
        for ch in text:
            if ch not in curr.children:
                return None
            curr = curr.children[ch]
        return curr

    # DFS helper to gather complete words under a subtree
    def _dfs_collect(self, node, path, results):
        if node.is_end_of_word:
            results.append("".join(path))
        for ch, child in sorted(node.children.items()):
            path.append(ch)
            self._dfs_collect(child, path, results)
            path.pop()


def main():
    trie = Trie()
    for word in ["trie", "tree", "traversal", "track", "topological"]:
        trie.insert(word)
    print("Starts with 'tr':", trie.starts_with("tr"))
    print("Suggestions for 'tr':", trie.autocomplete("tr"))


if __name__ == "__main__":
    main()