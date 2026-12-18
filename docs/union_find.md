# Union-Find (Disjoint Set Union)

Union-Find keeps track of connected components as pairs of items are joined.
With path compression and union by size or rank, operations are nearly
constant-time: O(alpha(n)) amortized, where alpha is the inverse Ackermann
function. Time bounds include work to produce results; extra-space bounds
exclude returned output.

## 1. Connectivity and component merging

`find` returns a component representative. `union` joins two components and
reports whether they were previously separate.

- Video: [Disjoint Set Union](https://www.youtube.com/watch?v=3ZRXX6DG3AI) — Aditya Verma

```python
parent = list(range(n))
size = [1] * n

def find(node):
    if parent[node] != node:
        parent[node] = find(parent[node])
    return parent[node]

def union(a, b):
    root_a, root_b = find(a), find(b)
    if root_a == root_b:
        return False
    if size[root_a] < size[root_b]:
        root_a, root_b = root_b, root_a
    parent[root_b] = root_a
    size[root_a] += size[root_b]
    return True
```

| Practice problem | Difficulty | Optimal time | Optimal extra space |
|---|---|---:|---:|
| [Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | Medium | O(n^2 * alpha(n)) | O(n) |
| [Accounts Merge](https://leetcode.com/problems/accounts-merge/) | Medium | O(E * alpha(E) + E log E) | O(E) |

`E` is the total number of email entries.

## 2. Cycle detection and minimum spanning trees

In an undirected graph, an edge whose endpoints already have the same
representative creates a cycle. Kruskal's algorithm uses this check while
processing edges from lowest weight to highest.

- Video: [Connected Components with Union Find](https://www.youtube.com/watch?v=8f1XPm4WOUc) — NeetCode

```text
for edge in edges sorted by weight:
    if union(edge.first, edge.second):
        add edge to the minimum spanning tree
```

The tree is complete after accepting `n - 1` edges.

| Practice problem | Difficulty | Optimal time | Optimal extra space |
|---|---|---:|---:|
| [Redundant Connection](https://leetcode.com/problems/redundant-connection/) (NC150) | Medium | O(n * alpha(n)) | O(n) |
| [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) (NC150) | Medium | O(n^2) with Prim; O(n^2 log n) with Kruskal | O(n) with Prim; O(n^2) with Kruskal |
