# Segment Tree with point set, delta update, and range sum queries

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

    # Set index idx to exact new value
    def set_value(self, idx, val):
        self._validate_index(idx)
        self._update(node=1, start=0, end=self.n - 1, idx=idx, val=val)

    # Add delta to existing value at index idx
    def add_delta(self, idx, delta):
        self._validate_index(idx)
        current_val = self.range_sum(idx, idx)
        self._update(node=1, start=0, end=self.n - 1, idx=idx, val=current_val + delta)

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

    def total_sum(self):
        return self.tree[1]

    def _validate_index(self, idx):
        if not (0 <= idx < self.n):
            raise IndexError(f"Index {idx} out of range [0, {self.n - 1}].")

    def _validate_range(self, l, r):
        if not (0 <= l <= r < self.n):
            raise IndexError(f"Invalid range [{l}, {r}] for size {self.n}.")


def main():
    st = SegmentTree([2, 4, 6, 8, 10])
    st.add_delta(2, 4)
    print("Range [1, 3]:", st.range_sum(1, 3))
    print("Total sum:", st.total_sum())


if __name__ == "__main__":
    main()