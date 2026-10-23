# Prefix tree (Trie) implementation for word insertion and lookup

class TrieNode:
    def __init__(self):
        # Map character to child TrieNode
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


def main():
    trie = Trie()
    trie.insert("graph")
    trie.insert("greedy")
    print("Search 'graph':", trie.search("graph"))
    print("Search 'grap':", trie.search("grap"))


if __name__ == "__main__":
    main()