# Graphs

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 1 | 11 | 0 |

Counts and tables cover core practice; related variants and advanced exercises
are in [optional practice](optional_practice.md).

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

| Practice problem | What it asks | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | --- | ---: | ---: | --- | --- |
| [Number of Islands](https://leetcode.com/problems/number-of-islands/) (NC150) | Count four-directionally connected land regions. | Medium | O(rows * cols) | O(rows * cols) | [NeetCode](https://www.youtube.com/watch?v=pV2kpPD66nE) | [Code](../practice/number_of_islands.py) |
| [Clone Graph](https://leetcode.com/problems/clone-graph/) (NC150) | Deep-copy all nodes and edges of a connected graph. | Medium | O(V + E) | O(V) | [NeetCode](https://www.youtube.com/watch?v=mQeF6bN8hMk) |  |
| [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) (NC150) | Find the minutes for simultaneous rot to reach every fresh orange. | Medium | O(rows * cols) | O(rows * cols) | [NeetCode](https://www.youtube.com/watch?v=y704fEOx0s0) | [Code](../practice/rotting_oranges.py) |
| [Number of Connected Components in an Undirected Graph](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/) (NC150) | Count connected components in an undirected graph. | Medium | O(V + E) | O(V + E) | [NeetCode](https://www.youtube.com/watch?v=8f1XPm4WOUc) |  |
| [Graph Valid Tree](https://leetcode.com/problems/graph-valid-tree/) (NC150) | Check whether the graph is connected and acyclic. | Medium | O(V + E) | O(V + E) | [NeetCode](https://www.youtube.com/watch?v=bXsUuownnoQ) |  |
| [Flood Fill](https://leetcode.com/problems/flood-fill/) | Recolor the four-directionally connected region from a starting pixel. | Easy | O(rows * cols) | O(rows * cols) | [Aditya Verma](https://www.youtube.com/watch?v=rIxAWaNZ9bo) |  |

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

| Practice problem | What it asks | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | --- | ---: | ---: | --- | --- |
| [Course Schedule](https://leetcode.com/problems/course-schedule/) (NC150) | Decide whether all courses can be finished. | Medium | O(V + E) | O(V + E) | [NeetCode](https://www.youtube.com/watch?v=EgI5nU9etnU) |  |
| [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) (NC150) | Return a valid ordering of courses or an empty list if impossible. | Medium | O(V + E) | O(V + E) | [NeetCode](https://www.youtube.com/watch?v=Akt3glAwyfY) | [Code](../practice/topological_sort.py) |
| [Find All Possible Recipes from Given Supplies](https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/) | Find recipes that can be made from available supplies and other recipes. | Medium | O(V + E) | O(V + E) | [NeetCode](https://www.youtube.com/watch?v=AQrsAc3EcyQ) |  |

For Recipes, begin with available supplies rather than every zero-indegree
ingredient: an ingredient with no source is not necessarily available.
Here, V counts distinct names and E counts ingredient relationships, assuming
constant-time hashing of names.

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

| Practice problem | What it asks | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | --- | ---: | ---: | --- | --- |
| [Network Delay Time](https://leetcode.com/problems/network-delay-time/) (NC150) | Find the latest shortest-path arrival time from a source. | Medium | O((V + E) log V) | O(V + E) | [NeetCode](https://www.youtube.com/watch?v=EaphyqKU4PQ) |  |
| [Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) | Minimize the largest height difference along a grid path. | Medium | O(rows * cols * log(rows * cols)) | O(rows * cols) | [NeetCode](https://www.youtube.com/watch?v=XQlxCCx2vI4) |  |
| [Number of Ways to Arrive at Destination](https://leetcode.com/problems/number-of-ways-to-arrive-at-destination/) | Count the shortest paths to the destination. | Medium | O((V + E) log V) | O(V + E) | [NeetCode](https://www.youtube.com/watch?v=VFCzKOH1hnk) |  |

For Minimum Effort, a path's cost is its largest edge rather than a sum.
For Number of Ways, also track how many paths achieve each shortest distance.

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

Additional exercises for this pattern are in [optional practice](optional_practice.md).

## 5. Cycle detection with DFS state

**Use it when:** You need to detect cycles in directed or undirected graphs,
or measure cycle length in a graph where each node has at most one outgoing
edge.

In an undirected graph, track each node's parent while traversing; a visited
neighbor other than the parent indicates a cycle. In a directed graph, use
active-stack state to distinguish a back edge from an already completed path.
For a functional graph, timestamp the current traversal to measure any cycle
that it closes.

Additional exercises for this pattern are in [optional practice](optional_practice.md).
