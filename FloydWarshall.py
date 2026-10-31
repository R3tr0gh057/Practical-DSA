# Floyd-Warshall all-pairs shortest path algorithm implementation

class FloydWarshallSolver:
    def __init__(self, vertices):
        self.vertices = list(dict.fromkeys(vertices))
        self.n = len(self.vertices)
        self.index = {node: idx for idx, node in enumerate(self.vertices)}
        self.dist = [[float("inf")] * self.n for _ in range(self.n)]

        for i in range(self.n):
            self.dist[i][i] = 0

    # Set directed edge weight between u and v
    def add_edge(self, u, v, weight):
        if u not in self.index or v not in self.index:
            raise KeyError("Vertex not found in graph.")
        i, j = self.index[u], self.index[v]
        self.dist[i][j] = min(self.dist[i][j], weight)

    # Compute all-pairs shortest paths via intermediate vertex relaxation
    def compute_shortest_paths(self):
        matrix = [row[:] for row in self.dist]

        for k in range(self.n):
            for i in range(self.n):
                for j in range(self.n):
                    if matrix[i][k] != float("inf") and matrix[k][j] != float("inf"):
                        via_k = matrix[i][k] + matrix[k][j]
                        if via_k < matrix[i][j]:
                            matrix[i][j] = via_k

        return matrix


def main():
    fw = FloydWarshallSolver(["A", "B", "C", "D"])
    fw.add_edge("A", "B", 5)
    fw.add_edge("B", "C", 3)
    fw.add_edge("A", "D", 15)
    fw.add_edge("C", "D", 1)
    result = fw.compute_shortest_paths()
    for row in result:
        print(row)


if __name__ == "__main__":
    main()