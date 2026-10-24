# Disjoint Set Union (Union-Find) with path compression and union by rank

class DisjointSet:
    def __init__(self, n):
        # Each element starts as its own parent
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    # Find representative root with path compression
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    # Union two sets using rank heuristic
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


def main():
    dsu = DisjointSet(6)
    dsu.union(0, 1)
    dsu.union(1, 2)
    print("0 and 2 connected:", dsu.find(0) == dsu.find(2))
    print("0 and 3 connected:", dsu.find(0) == dsu.find(3))
    print("Active components:", dsu.components)


if __name__ == "__main__":
    main()