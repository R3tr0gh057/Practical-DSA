# Bellman-Ford shortest path algorithm supporting negative edge weights

class BellmanFordGraph:
    def __init__(self, vertices):
        # Store vertex list and directed weighted edges as (u, v, weight)
        self.vertices = list(vertices)
        self.edges = []

    # Add directed edge from u to v with given weight
    def add_edge(self, u, v, weight):
        if u not in self.vertices or v not in self.vertices:
            raise KeyError("Both vertices must exist in the graph.")
        self.edges.append((u, v, weight))

    # Relax all edges V - 1 times to compute shortest distances
    def shortest_paths(self, source):
        if source not in self.vertices:
            raise KeyError(f"Source vertex '{source}' not found.")

        dist = {v: float("inf") for v in self.vertices}
        dist[source] = 0

        for _ in range(len(self.vertices) - 1):
            for u, v, w in self.edges:
                if dist[u] != float("inf") and dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w

        return dist


def main():
    g = BellmanFordGraph(["A", "B", "C", "D"])
    g.add_edge("A", "B", 4)
    g.add_edge("A", "C", 5)
    g.add_edge("C", "B", -3)
    g.add_edge("B", "D", 2)
    print("Distances from A:", g.shortest_paths("A"))


if __name__ == "__main__":
    main()