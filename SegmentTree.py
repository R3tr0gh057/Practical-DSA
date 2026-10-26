# Segment Tree implementation with build, range sum query, and point update

class SegmentTree:
    def __init__(self, arr):
        if not arr:
            raise ValueError("Input array cannot be empty.")
        self.n = len(arr)
        self.tree = [0] * (4 * self.n)
        self._build(arr, node=1, start=0, end=self.n - 1)

    # Build segment tree recursively
    def _build(self, arr, node, start, end):
        if start == end:
            self.tree[node] = arr[start]
            return

        mid = (start + end) // 2
        self._build(arr, 2 * node, start, mid)
        self._build(arr, 2 * node + 1, mid + 1, end)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    # Query sum over inclusive range [l, r]
    def range_sum(self, l, r):
        self._validate_range(l, r)
        return self._query(node=1, start=0, end=self.n - 1, l=l, r=r)

    def _query(self, node, start, end, l, r):
        if r < start or end < l:
            return 0
        if l <= start and end <= r:
            return self.tree[node]

        mid = (start + end) // 2
        return self._query(2 * node, start, mid, l, r) + self._query(2 * node + 1, mid + 1, end, l, r)

    # Set index idx to new value and propagate sum upward
    def update(self, idx, val):
        if not (0 <= idx < self.n):
            raise IndexError(f"Index {idx} out of range [0, {self.n - 1}].")
        self._update(node=1, start=0, end=self.n - 1, idx=idx, val=val)

    def _update(self, node, start, end, idx, val):
        if start == end:
            self.tree[node] = val
            return

        mid = (start + end) // 2
        if idx <= mid:
            self._update(2 * node, start, mid, idx, val)
        else:
            self._update(2 * node + 1, mid + 1, end, idx, val)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def _validate_range(self, l, r):
        if not (0 <= l <= r < self.n):
            raise IndexError(f"Invalid range [{l}, {r}] for size {self.n}.")


def main():
    st = SegmentTree([1, 3, 5, 7, 9, 11])
    print("Initial sum [1, 3]:", st.range_sum(1, 3))
    st.update(1, 10)
    print("Updated sum [1, 3]:", st.range_sum(1, 3))


if __name__ == "__main__":
    main()