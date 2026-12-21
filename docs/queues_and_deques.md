# Queues and Deques

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 1 | 3 | 2 |

A queue is first-in, first-out (FIFO). A deque supports adding and removing
items at both ends. In Python, `collections.deque` provides O(1) end operations.
Time bounds include work to produce results; extra-space bounds exclude
returned output.

## 1. FIFO queues for streams and level-order traversal

**Use it when:** Items must be processed in arrival order, or a graph or tree
must be explored breadth-first, one level at a time.

Process items in the order they arrive. Queues are also the standard structure
for breadth-first search (BFS), which explores one level at a time.

- Video: [Breadth First Search](https://www.youtube.com/watch?v=PV_1eeXr9Bw) — Aditya Verma

```python
from collections import deque

queue = deque([start])
visited = {start}
while queue:
    current = queue.popleft()
    for neighbor in neighbors(current):
        if neighbor not in visited:
            visited.add(neighbor)
            queue.append(neighbor)
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Number of Recent Calls](https://leetcode.com/problems/number-of-recent-calls/) | Easy | O(1) amortized per call | O(window size) | [Deepti Talesra](https://www.youtube.com/watch?v=JaV5y7p-MjU) |  |
| [Design Circular Queue](https://leetcode.com/problems/design-circular-queue/) | Medium | O(1) per operation | O(k) | [NeetCode](https://www.youtube.com/watch?v=aBbsfn863oA) |  |
| [Design Hit Counter](https://leetcode.com/problems/design-hit-counter/) | Medium | O(1) amortized per call | O(300) for the fixed window | [Cracking FAANG](https://www.youtube.com/watch?v=MKihMUdG3O8) | [Code](../practice/hit_counter.py) |

## 2. Monotonic deque

**Use it when:** You need a minimum or maximum for each sliding window while
values expire from the window.

Keep candidate indices in increasing or decreasing value order. Remove expired
indices from the front and dominated candidates from the back.

- Video: [Maximum of All Subarrays of Size K](https://www.youtube.com/watch?v=xFJXtB5vSmM) — Aditya Verma

```python
from collections import deque

candidates = deque()
for right, value in enumerate(nums):
    while candidates and nums[candidates[-1]] <= value:
        candidates.pop()
    candidates.append(right)
    if candidates[0] <= right - window_size:
        candidates.popleft()
    if right >= window_size - 1:
        record(nums[candidates[0]])
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) (NC150) | Hard | O(n) | O(k), excluding output | [Maximum of All Subarrays of Size K](https://www.youtube.com/watch?v=xFJXtB5vSmM) |  |
| [Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit](https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/) | Medium | O(n) | O(n) | [NeetCodeIO](https://www.youtube.com/watch?v=V-ecDfY5xEw) |  |
| [Shortest Subarray with Sum at Least K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) | Hard | O(n) | O(n) | [NeetCodeIO](https://www.youtube.com/watch?v=5AY70aAHZiQ) |  |

For level-order traversal, see [Trees and BSTs](trees_and_bsts.md); for grid
BFS, see [Graphs](graphs.md).
