# Segment Tree implementation for range sum queries and point updates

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
        left_child = 2 * node
        right_child = 2 * node + 1

        self._build(arr, left_child, start, mid)
        self._build(arr, right_child, mid + 1, end)
        self.tree[node] = self.tree[left_child] + self.tree[right_child]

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
        left_sum = self._query(2 * node, start, mid, l, r)
        right_sum = self._query(2 * node + 1, mid + 1, end, l, r)
        return left_sum + right_sum

    def _validate_range(self, l, r):
        if not (0 <= l <= r < self.n):
            raise IndexError(f"Invalid range [{l}, {r}] for size {self.n}.")


def main():
    st = SegmentTree([1, 3, 5, 7, 9, 11])
    print("Sum [1, 3]:", st.range_sum(1, 3))


if __name__ == "__main__":
    main()