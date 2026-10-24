# Disjoint Set Union (Union-Find) CLI with dictionary dispatch

class DisjointSet:
    def __init__(self, n):
        if n <= 0:
            raise ValueError("Set size must be positive.")
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    # Find representative root with path compression
    def find(self, x):
        self._validate_index(x)
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    # Merge two components by rank
    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)
        if root_a == root_b:
            return False

        if self.rank[root_a] < self.rank[root_b]:
            self.parent[root_a] = root_b
        elif self.rank[root_a] > self.rank[root_b]:
            self.parent[root_b] = root_a
        else:
            self.parent[root_b] = root_a
            self.rank[root_a] += 1

        self.components -= 1
        return True

    # Check if two elements belong to the same set
    def connected(self, a, b):
        return self.find(a) == self.find(b)

    def _validate_index(self, x):
        if not (0 <= x < len(self.parent)):
            raise IndexError(f"Index {x} out of range [0, {len(self.parent) - 1}].")


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Enter an integer.")


def handle_union(dsu):
    try:
        a = read_int("First element: ")
        b = read_int("Second element: ")
        merged = dsu.union(a, b)
        print("Merged components." if merged else "Elements already in same set.")
    except (ValueError, IndexError) as err:
        print(f"Error: {err}")


def handle_connected(dsu):
    try:
        a = read_int("First element: ")
        b = read_int("Second element: ")
        print("Connected." if dsu.connected(a, b) else "Not connected.")
    except (ValueError, IndexError) as err:
        print(f"Error: {err}")


def handle_components(dsu):
    print("Total connected components:", dsu.components)


def main():
    while True:
        try:
            size = read_int("Enter number of elements (N): ")
            dsu = DisjointSet(size)
            break
        except ValueError as err:
            print(f"Error: {err}")

    # Dictionary dispatch avoids repetitive if/elif ladders
    actions = {
        "union": handle_union,
        "connected": handle_connected,
        "components": handle_components,
    }

    while True:
        cmd = input("\nCommand (union/connected/components/exit): ").strip().lower()
        if cmd == "exit":
            print("Exiting program.")
            break
        if cmd in actions:
            actions[cmd](dsu)
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()