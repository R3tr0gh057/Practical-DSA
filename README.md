# Practical-DSA

Real-world applications of Data Structures and Algorithms implemented primarily in Python, with performance-critical modules in C++. Built around system design trade-offs, operational complexity, and the *why* behind every implementation choice rather than boilerplate textbook snippets.

## Design Philosophy

- **First-Principles & Trade-Offs:** Prioritizes time/space complexity, data layout, and failure modes over rote academic templates.
- **Modular & Reusable:** Encapsulates state inside classes and functions with `if __name__ == "__main__":` guards so modules can be imported cleanly or run as interactive CLIs.
- **Dictionary Dispatch Over Rigid Branching:** Routes CLI commands and modes through lookup dictionaries instead of repetitive `if-elif-else` ladders.
- **Defensive Input Handling:** Validates boundaries, types, and edge cases early so interactive runs fail loudly and predictably.

## Repository Structure

```text
Practical-DSA/
--- linear_structures/     # Stacks, queues, and bracket/sequence validation
--- searching/             # Linear and rotated-array search utilities
--- sorting/               # Comparison, distribution, and divide-and-conquer sorts
--- trees/                 # BSTs, prefix tries, and range-query segment trees
--- graphs/                # Disjoint sets, topological ordering, and shortest paths
--- dynamic_programming/   # Memoized/tabulated optimization and sequence problems
--- misc/                  # Multi-utility math and string operation modules
--- LICENSE
--- README.md
```

## Category Overview

| Folder | Focus Areas |
| :--- | :--- |
| `linear_structures/` | LIFO/FIFO mechanics, capacity bounds, and stack-based syntax checks |
| `searching/` | Sequential scans, index lookups, and binary search on rotated ranges |
| `sorting/` | Partitioning, merging, digit-bucket passes, and swap/comparison trade-offs |
| `trees/` | Ordered search trees, prefix autocomplete/lookups, and interval sum/updates |
| `graphs/` | Union-Find connectivity, DAG ordering, and single/all-pairs shortest paths |
| `dynamic_programming/` | Optimal substructure, state transitions, path/slice recovery, and space reduction |
| `misc/` | Encapsulated utility classes with dictionary-dispatched CLI workflows |

## Usage

Run any module directly from the repository root:

```bash
python <category>/<ScriptName>.py
```

For implementation details, time/space complexity notes, and per-script breakdowns, check the `README.md` inside each category folder.
