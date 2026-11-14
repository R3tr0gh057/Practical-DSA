# Searching

Lookup and boundary-search utilities covering sequential scans and binary search over rotated sorted arrays.

## Modules

### `SearchAlgorithms.py`
- **Core Mechanics:** `SearchEngine` provides first-occurrence and all-occurrence linear scans alongside binary search helpers to find the minimum element or a target index in a rotated sorted array.
- **Design & Trade-Offs:** Uses $O(N)$ linear scans for unsorted/multi-match queries and $O(\log N)$ halving on rotated monotonic segments (with duplicate-safe shrinkage when `mid == right`), routed via dictionary dispatch.
