# Prefix tree (Trie) CLI using dictionary dispatch

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    # Insert normalized word into the Trie
    def insert(self, word):
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
        curr.is_end_of_word = True

    # Check if exact word exists
    def search(self, word):
        node = self._find_node(word)
        return bool(node and node.is_end_of_word)

    # Check if any word starts with prefix
    def starts_with(self, prefix):
        return self._find_node(prefix) is not None

    # Return all words matching prefix in lexicographical order
    def autocomplete(self, prefix):
        start_node = self._find_node(prefix)
        if not start_node:
            return []

        suggestions = []
        self._dfs_collect(start_node, list(prefix), suggestions)
        return suggestions

    def _find_node(self, text):
        curr = self.root
        for ch in text:
            if ch not in curr.children:
                return None
            curr = curr.children[ch]
        return curr

    def _dfs_collect(self, node, path, results):
        if node.is_end_of_word:
            results.append("".join(path))
        for ch, child in sorted(node.children.items()):
            path.append(ch)
            self._dfs_collect(child, path, results)
            path.pop()


def op_insert(trie):
    word = input("Enter word to insert: ").strip().lower()
    if not word:
        print("Word cannot be empty.")
        return
    trie.insert(word)
    print(f"Inserted '{word}'.")


def op_search(trie):
    word = input("Enter word to search: ").strip().lower()
    print("Found." if trie.search(word) else "Not found.")


def op_prefix(trie):
    prefix = input("Enter prefix: ").strip().lower()
    print("Prefix exists." if trie.starts_with(prefix) else "No words with this prefix.")


def op_suggest(trie):
    prefix = input("Enter prefix for suggestions: ").strip().lower()
    matches = trie.autocomplete(prefix)
    print("Suggestions:", matches if matches else "None")


def main():
    trie = Trie()
    # Dictionary dispatch for clean command routing
    commands = {
        "insert": op_insert,
        "search": op_search,
        "prefix": op_prefix,
        "suggest": op_suggest,
    }

    while True:
        choice = input("\nCommand (insert/search/prefix/suggest/exit): ").strip().lower()
        if choice == "exit":
            print("Exiting program.")
            break
        if choice in commands:
            commands[choice](trie)
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()