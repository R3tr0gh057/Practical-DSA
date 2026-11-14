# Sorting

Comparison, divide-and-conquer, and non-comparison digit-bucket sorting algorithms instrumented with execution metrics and mode selection.

## Modules

### `BubbleSort.py`
- **Core Mechanics:** `BubbleSorter` performs adjacent swaps in ascending or descending order while tracking pass and swap counts.
- **Design & Trade-Offs:** Includes an early-exit flag when a full pass makes zero swaps, bringing best-case behavior on already-sorted inputs down to $O(N)$ while keeping worst-case at $O(N^2)`.

### `SelectionSort.py`
- **Core Mechanics:** `SelectionSorter` selects the minimum or maximum element from the unsorted suffix per pass and tracks comparisons and swaps.
- **Design & Trade-Offs:** Minimizes total swaps to at most $O(N)$ even on reverse-ordered data, though comparisons remain $O(N^2)$ regardless of initial order.

### `MergeSort.py`
- **Core Mechanics:** `MergeSorter` recursively splits slices, merges sorted halves in ascending or descending order, and records comparison counts.
- **Design & Trade-Offs:** Guarantees $O(N \log N)$ time across best, average, and worst cases at the cost of $O(N)$ auxiliary space during merging.

### `QuickSort.py`
- **Core Mechanics:** `QuickSorter` partitions subarrays around a pivot (randomized or fixed last element) and tracks partition and swap counts.
- **Design & Trade-Offs:** Averages $O(N \log N)$ time with in-place partitioning; randomized pivot selection reduces the likelihood of $O(N^2)$ worst-case behavior on skewed or pre-sorted inputs.

### `RadixSort.py`
- **Core Mechanics:** `RadixSorter` performs LSD bucket passes across digit places in a configurable base, splitting negatives and non-negatives to support signed integers.
- **Design & Trade-Offs:** Achieves linear-time $O(d \cdot (N + b))$ sorting for fixed-width integers without element comparisons, at the expense of extra bucket memory.
