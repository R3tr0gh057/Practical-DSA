# Bellman-Ford shortest path algorithm with negative cycle detection and path recovery

class BellmanFordGraph:
    def __init__(self, vertices):
        self.vertices = list(vertices)
        self.edges = []

    # Add directed weighted edge u -> v
    def add_edge(self, u, v, weight):
        if u not in self.vertices or v not in self.vertices:
            raise KeyError("Both vertices must exist in the graph.")
        self.edges.append((u, v, weight))

    # Run relaxation and check Vth pass for negative-weight cycles
    def solve(self, source):
        if source not in self.vertices:
            raise KeyError(f"Source vertex '{source}' not found.")

        dist = {v: float("inf") for v in self.vertices}
        parent = {v: None for v in self.vertices}
        dist[source] = 0

        for _ in range(len(self.vertices) - 1):
            updated = False
            for u, v, w in self.edges:
                if dist[u] != float("inf") and dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    parent[v] = u
                    updated = True
            if not updated:
                break

        has_negative_cycle = False
        for u, v, w in self.edges:
            if dist[u] != float("inf") and dist[u] + w < dist[v]:
                has_negative_cycle = True
                break

        return has_negative_cycle, dist, parent

    # Reconstruct shortest path from source to target if no negative cycle affects reachability
    def reconstruct_path(self, parent, dist, target):
        if target not in dist or dist[target] == float("inf"):
            return []

        path = []
        curr = target
        while curr is not None:
            path.append(curr)
            curr = parent[curr]
        path.reverse()
        return path


def main():
    g = BellmanFordGraph(["0", "1", "2", "3"])
    g.add_edge("0", "1", 1)
    g.add_edge("1", "2", 3)
    g.add_edge("2", "3", 2)
    g.add_edge("1", "3", 7)

    neg_cycle, dist, parent = g.solve("0")
    print("Negative cycle:", neg_cycle)
    print("Distances:", dist)
    print("Path 0 -> 3:", " -> ".join(g.reconstruct_path(parent, dist, "3")))


if __name__ == "__main__":
    main()