# Floyd-Warshall all-pairs shortest path solver with full path reconstruction

class FloydWarshallSolver:
    def __init__(self, vertices):
        self.vertices = list(dict.fromkeys(vertices))
        self.n = len(self.vertices)
        self.index = {node: idx for idx, node in enumerate(self.vertices)}
        self.dist = [[float("inf")] * self.n for _ in range(self.n)]
        self.next_hop = [[None] * self.n for _ in range(self.n)]

        for i in range(self.n):
            self.dist[i][i] = 0
            self.next_hop[i][i] = i

    # Set directed edge weight between u and v
    def add_edge(self, u, v, weight):
        if u not in self.index or v not in self.index:
            raise KeyError("Vertex not found in graph.")
        i, j = self.index[u], self.index[v]
        if weight < self.dist[i][j]:
            self.dist[i][j] = weight
            self.next_hop[i][j] = j

    # Run Floyd-Warshall and return distance and next-hop matrices
    def compute(self):
        dist = [row[:] for row in self.dist]
        nxt = [row[:] for row in self.next_hop]

        for k in range(self.n):
            for i in range(self.n):
                if dist[i][k] == float("inf"):
                    continue
                for j in range(self.n):
                    if dist[k][j] == float("inf"):
                        continue
                    candidate = dist[i][k] + dist[k][j]
                    if candidate < dist[i][j]:
                        dist[i][j] = candidate
                        nxt[i][j] = nxt[i][k]

        return dist, nxt

    # Reconstruct shortest path from vertex u to vertex v
    def get_path(self, u, v, dist, nxt):
        if u not in self.index or v not in self.index:
            raise KeyError("Vertex not found in graph.")
        i, j = self.index[u], self.index[v]
        if dist[i][j] == float("inf") or nxt[i][j] is None:
            return []

        path = [u]
        curr = i
        while curr != j:
            curr = nxt[curr][j]
            path.append(self.vertices[curr])
        return path


def main():
    fw = FloydWarshallSolver(["A", "B", "C", "D"])
    fw.add_edge("A", "B", 5)
    fw.add_edge("B", "C", 3)
    fw.add_edge("A", "D", 15)
    fw.add_edge("C", "D", 1)

    dist, nxt = fw.compute()
    print("Shortest path A -> D:", " -> ".join(fw.get_path("A", "D", dist, nxt)))


if __name__ == "__main__":
    main()