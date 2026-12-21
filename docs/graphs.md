# Graphs

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 0 | 14 | 1 |

Represent a graph with an adjacency list, then choose traversal based on the
question: DFS/BFS for reachability, topological order for dependencies, and
Dijkstra for nonnegative weighted shortest paths. Let V be vertices and E be
edges. Time bounds include work to produce results; extra-space bounds exclude
returned output.

## 1. Adjacency lists with DFS or BFS

**Use it when:** The input is a network and you need to explore reachability,
connected components, or shortest paths in an unweighted graph.

Store neighbors for each node. Mark nodes visited when adding them to a stack
or queue so they are not processed repeatedly.
For an undirected graph, add each edge in both directions.

- Videos: [Number of Islands](https://www.youtube.com/watch?v=pV2kpPD66nE) — NeetCode;
  [Breadth First Search](https://www.youtube.com/watch?v=PV_1eeXr9Bw) — Aditya Verma

```python
graph = [[] for _ in range(node_count)]
for source, destination in edges:
    graph[source].append(destination)

visited = {start}
stack = [start]
while stack:
    node = stack.pop()
    for neighbor in graph[node]:
        if neighbor not in visited:
            visited.add(neighbor)
            stack.append(neighbor)
```

Use a queue instead of a stack for BFS and shortest paths in unweighted graphs.

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Number of Islands](https://leetcode.com/problems/number-of-islands/) (NC150) | Medium | O(rows * cols) | O(rows * cols) | [Number of Islands](https://www.youtube.com/watch?v=pV2kpPD66nE) | [Code](../practice/number_of_islands.py) |
| [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) (NC150) | Medium | O(rows * cols) | O(rows * cols) | [NeetCode](https://www.youtube.com/watch?v=iJGr1OtmH0c) |  |
| [Clone Graph](https://leetcode.com/problems/clone-graph/) (NC150) | Medium | O(V + E) | O(V) | [NeetCode](https://www.youtube.com/watch?v=mQeF6bN8hMk) |  |
| [Walls and Gates](https://leetcode.com/problems/walls-and-gates/) (NC150) | Medium | O(rows * cols) | O(rows * cols) | [NeetCode](https://www.youtube.com/watch?v=e69C6xhiSQE) |  |
| [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) (NC150) | Medium | O(rows * cols) | O(rows * cols) | [NeetCode](https://www.youtube.com/watch?v=y704fEOx0s0) | [Code](../practice/rotting_oranges.py) |
| [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) (NC150) | Medium | O(rows * cols) | O(rows * cols) | [NeetCode](https://www.youtube.com/watch?v=s-VkcjHqkGI) |  |
| [Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) (NC150) | Medium | O(rows * cols) | O(rows * cols) | [NeetCode](https://www.youtube.com/watch?v=9z2BunfoZ5Y) |  |
| [Number of Connected Components in an Undirected Graph](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/) (NC150) | Medium | O(V + E) | O(V + E) | [NeetCode](https://www.youtube.com/watch?v=8f1XPm4WOUc) |  |
| [Graph Valid Tree](https://leetcode.com/problems/graph-valid-tree/) (NC150) | Medium | O(V + E) | O(V + E) | [NeetCode](https://www.youtube.com/watch?v=bXsUuownnoQ) |  |
| [Word Ladder](https://leetcode.com/problems/word-ladder/) (NC150) | Hard | O(N * L^2) | O(N * L^2) | [NeetCode](https://www.youtube.com/watch?v=h9iTnkgv05E) |  |

For Word Ladder, `N` is the number of words and `L` is their length.

## 2. Topological ordering with Kahn's algorithm

**Use it when:** Tasks have prerequisite relationships and you need a valid
execution order or to detect circular dependencies.

For a directed acyclic graph, repeatedly take nodes with indegree zero and
remove their outgoing edges. If not all nodes are processed, a cycle exists.

- Video: [Course Schedule](https://www.youtube.com/watch?v=EgI5nU9etnU) — NeetCode

```python
from collections import deque

queue = deque(node for node in graph if indegree[node] == 0)
order = []
while queue:
    node = queue.popleft()
    order.append(node)
    for neighbor in graph[node]:
        indegree[neighbor] -= 1
        if indegree[neighbor] == 0:
            queue.append(neighbor)
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Course Schedule](https://leetcode.com/problems/course-schedule/) (NC150) | Medium | O(V + E) | O(V + E) | [Course Schedule](https://www.youtube.com/watch?v=EgI5nU9etnU) |  |
| [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) (NC150) | Medium | O(V + E) | O(V + E) | [NeetCode](https://www.youtube.com/watch?v=Akt3glAwyfY) | [Code](../practice/topological_sort.py) |

## 3. Dijkstra's algorithm

**Use it when:** You need shortest paths from a source and every edge weight is
nonnegative.

For nonnegative edge weights, use a min-heap to process the unvisited node
with the smallest known distance.

- Video: [Network Delay Time](https://www.youtube.com/watch?v=EaphyqKU4PQ) — NeetCode

```python
import heapq

dist = [float("inf")] * node_count
dist[start] = 0
heap = [(0, start)]
while heap:
    distance, node = heapq.heappop(heap)
    if distance != dist[node]:
        continue
    for neighbor, weight in graph[node]:
        candidate = distance + weight
        if candidate < dist[neighbor]:
            dist[neighbor] = candidate
            heapq.heappush(heap, (candidate, neighbor))
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Network Delay Time](https://leetcode.com/problems/network-delay-time/) (NC150) | Medium | O((V + E) log V) | O(V + E) | [Network Delay Time](https://www.youtube.com/watch?v=EaphyqKU4PQ) |  |
| [Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) | Medium | O(RC log(RC)) | O(RC) | [NeetCodeIO](https://www.youtube.com/watch?v=XQlxCCx2vI4) |  |

Do not use Dijkstra when edges can have negative weights.

## 4. Bounded shortest paths with Bellman-Ford

**Use it when:** You need shortest paths with negative edge weights or a limit
on the number of edges or stops in a path.

When a path may use at most a fixed number of edges, relax all edges once per
round using a snapshot of the previous distances.

- Video: [Cheapest Flights Within K Stops](https://www.youtube.com/watch?v=5eIK3zUdYmE) — NeetCode

```python
distance = [float("inf")] * node_count
distance[source] = 0
for _ in range(max_stops + 1):
    next_distance = distance.copy()
    for start, end, price in flights:
        if distance[start] != float("inf"):
            next_distance[end] = min(
                next_distance[end],
                distance[start] + price,
            )
    distance = next_distance
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) (NC150) | Medium | O((k + 1) * (V + E)) | O(V) | [Cheapest Flights Within K Stops](https://www.youtube.com/watch?v=5eIK3zUdYmE) |  |
