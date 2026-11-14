# Trees

Hierarchical and interval-indexed tree structures for ordered search, prefix matching, and range aggregation.

## Modules

### `BinarySearchTree.py`
- **Core Mechanics:** `BinarySearchTree` over `TreeNode` supports insertion, iterative search, minimum-key lookup, and inorder/preorder traversals through a dictionary-dispatched CLI.
- **Design & Trade-Offs:** Delivers $O(\log N)$ average search/insert/min operations on balanced trees and natural sorted output via inorder traversal, degrading toward $O(N)$ if inserted in strictly monotonic order.

### `TriePrefixTree.py`
- **Core Mechanics:** `Trie` over `TrieNode` handles word insertion, exact word lookup, prefix checks, and sorted DFS autocomplete suggestions.
- **Design & Trade-Offs:** Prefix lookups scale with key length $O(L)$ rather than dictionary size, trading extra node memory for fast prefix filtering and autocomplete.

### `SegmentTree.py`
- **Core Mechanics:** `SegmentTree` builds a $4N$ array-backed tree supporting inclusive range-sum queries, point updates, delta updates, and total-sum inspection.
- **Design & Trade-Offs:** Both range queries and point updates run in $O(\log N)$ time with $O(N)$ build time and $O(N)$ space, avoiding $O(N)$ recomputation on repeated range queries after edits.
