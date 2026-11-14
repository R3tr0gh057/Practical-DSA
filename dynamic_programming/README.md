# Dynamic Programming

Optimization and sequence-alignment problems solved via bottom-up state transitions, path/subarray recovery, and rolling-space reduction.

## Modules

### `CoinChange.py`
- **Core Mechanics:** `CoinChangeSolver` computes minimum coins for a target amount, reconstructs a valid coin breakdown, and counts distinct coin combinations.
- **Design & Trade-Offs:** Uses bottom-up DP over denominations and amounts in $O(A \cdot C)$ time and $O(A)$ space, avoiding greedy failures on non-canonical coin sets.

### `LongestCommonSubsequence.py`
- **Core Mechanics:** `LCSSolver` computes LCS length and backtracks through the DP table to reconstruct a common subsequence string.
- **Design & Trade-Offs:** Full table construction takes $O(M \cdot N)$ time and space for path recovery, while a rolling-row variant reduces space to $O(\min(M, N))$ when only length is needed.

### `EditDistance.py`
- **Core Mechanics:** `EditDistanceSolver` computes minimum Levenshtein edit distance (insert, delete, replace) and backtracks concrete edit steps with indices.
- **Design & Trade-Offs:** Balances $O(M \cdot N)$ DP evaluation with two-row space optimization for distance-only queries and explicit step tracing for diff/correction inspection.

### `MaxSubarrayProduct.py`
- **Core Mechanics:** `MaxProductSolver` finds the maximum product of a contiguous subarray and can recover the exact subarray slice.
- **Design & Trade-Offs:** Tracks both maximum and minimum running products per step in $O(N)$ time and $O(1)$ space so negative values flipping signs are handled cleanly without quadratic pair checks.
