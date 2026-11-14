# Segment Tree interactive CLI using dictionary dispatch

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


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Enter an integer.")


def parse_initial_array():
    while True:
        tokens = input("Enter space-separated integers for base array: ").strip().split()
        if not tokens:
            print("Array cannot be empty.")
            continue
        try:
            return [int(t) for t in tokens]
        except ValueError:
            print("Enter valid integers only.")


def handle_query(st):
    try:
        l = read_int("Left index (l): ")
        r = read_int("Right index (r): ")
        print(f"Sum [{l}, {r}] = {st.range_sum(l, r)}")
    except IndexError as err:
        print(f"Error: {err}")


def handle_set(st):
    try:
        idx = read_int("Target index: ")
        val = read_int("New value: ")
        st.set_value(idx, val)
        print(f"Updated index {idx} to {val}.")
    except IndexError as err:
        print(f"Error: {err}")


def handle_delta(st):
    try:
        idx = read_int("Target index: ")
        delta = read_int("Delta value to add: ")
        st.add_delta(idx, delta)
        print(f"Added {delta} at index {idx}.")
    except IndexError as err:
        print(f"Error: {err}")


def handle_total(st):
    print("Total array sum:", st.total_sum())


def main():
    arr = parse_initial_array()
    st = SegmentTree(arr)

    # Dictionary dispatch for clean command routing
    actions = {
        "query": handle_query,
        "set": handle_set,
        "delta": handle_delta,
        "total": handle_total,
    }

    while True:
        cmd = input("\nCommand (query/set/delta/total/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in actions:
            actions[cmd](st)
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()