# Graphs

Graph connectivity, dependency ordering, and shortest-path algorithms across weighted, directed, and dynamic component graphs.

## Modules

### `UnionFind.py`
- **Core Mechanics:** `DisjointSet` tracks connected components and supports union, connectivity queries, and component counts via an interactive CLI.
- **Design & Trade-Offs:** Combines path compression and union by rank to achieve nearly constant amortized $O(\alpha(N))$ time per operation with bounds checks on indices.

### `TopologicalSort.py`
- **Core Mechanics:** `DirectedGraph` implements Kahn's algorithm using indegree tracking and a queue, reporting cycle detection alongside valid ordering and graph stats.
- **Design & Trade-Offs:** Runs in $O(V + E)$ time and naturally flags cyclic graphs when fewer than $V$ nodes are ordered, making it direct for dependency and build-order checks.

### `DijkstraShortestPath.py`
- **Core Mechanics:** `WeightedGraph` computes shortest distances and reconstructs paths from a source vertex using a min-heap (`heapq`) and predecessor map.
- **Design & Trade-Offs:** Runs in $O((V + E) \log V)$ time with lazy stale-entry skipping, requiring non-negative edge weights to guarantee greedy optimality.

### `BellmanFord.py`
- **Core Mechanics:** `BellmanFordGraph` relaxes edges up to $V - 1$ times, detects negative-weight cycles, and reconstructs shortest paths.
- **Design & Trade-Offs:** Handles negative edge weights and cycle detection in $O(V \cdot E)$ time (with early exit if a pass makes no updates), trading speed for broader weight support than Dijkstra.

### `FloydWarshall.py`
- **Core Mechanics:** `FloydWarshallSolver` computes all-pairs shortest distances, builds a next-hop matrix for path recovery, and checks diagonal entries for negative cycles.
- **Design & Trade-Offs:** Solves all pairs densely in $O(V^3)$ time and $O(V^2)$ space, ideal for small-to-medium graphs or repeated pair queries once precomputed.
