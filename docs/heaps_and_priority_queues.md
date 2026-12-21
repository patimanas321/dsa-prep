# Heaps and Priority Queues

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 2 | 5 | 2 |

A heap keeps the smallest (or largest, using negated values) item available at
its root. It is useful when repeatedly selecting the next highest- or
lowest-priority item. Time bounds include work to produce results; extra-space
bounds exclude returned output. The tables describe the heap-based approach.

## 1. Keep the best K candidates

**Use it when:** You need the largest or smallest K items without fully sorting
all candidates, especially in a stream.

Maintain a heap of at most K items. The root is the candidate to remove when a
better item arrives.

- Video: [Top K Frequent Elements](https://www.youtube.com/watch?v=YPTqKIgVk-k) — NeetCode

```python
import heapq

heap = []
for value in values:
    heapq.heappush(heap, value)
    if len(heap) > k:
        heapq.heappop(heap)
```

| Practice problem | Difficulty | Heap-approach time | Heap extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) (NC150) | Medium | O(n log k) | O(k) | [NeetCode](https://www.youtube.com/watch?v=XEmy13g1Qxc) | [Code](../practice/kth_largest_element.py) |
| [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) (NC150) | Medium | O(n + u log k) with a heap | O(u) | [Top K Frequent Elements](https://www.youtube.com/watch?v=YPTqKIgVk-k) |  |
| [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) (NC150) | Medium | O(n log k) | O(k) | [NeetCode](https://www.youtube.com/watch?v=rI2EBUEMfTk) |  |
| [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) (NC150) | Easy | O(log k) per add | O(k) | [NeetCode](https://www.youtube.com/watch?v=hOjcdrqMoQ8) |  |
| [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) (NC150) | Easy | O(n log n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=B-QCq79-Vfw) |  |
| [Task Scheduler](https://leetcode.com/problems/task-scheduler/) (NC150) | Medium | O(n log c) with a heap | O(c) | [NeetCode](https://www.youtube.com/watch?v=s8p8ukTyA2I) |  |
| [Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/) | Medium | O(n + u + k log u) | O(u) | [Cracking FAANG](https://www.youtube.com/watch?v=x9MGKyY7GqU) | [Code](../practice/top_k_frequent_words.py) |

Here, `u` is the number of distinct values or words and `k` is the requested
result count. Top K Frequent Words must order ties lexicographically. Some
problems have other approaches with different time/space tradeoffs; for
example, bucket selection can solve Top K Frequent Elements in O(n) time and
O(n) space. For Task Scheduler, `c` is the number of distinct task types.

## 2. Two heaps for a changing median

**Use it when:** Values arrive over time and you need the median after each
insertion.

Keep the lower half in a max-heap and the upper half in a min-heap. Balance
their sizes so their roots give the middle value(s).

- Video: [Find Median from Data Stream](https://www.youtube.com/watch?v=itmhHWaHupI) — NeetCode

```python
import heapq

lower = []  # Store negatives to simulate a max-heap.
upper = []

heapq.heappush(lower, -value)
heapq.heappush(upper, -heapq.heappop(lower))
if len(upper) > len(lower):
    heapq.heappush(lower, -heapq.heappop(upper))
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) (NC150) | Hard | O(log n) per add; O(1) per median | O(n) | [Find Median from Data Stream](https://www.youtube.com/watch?v=itmhHWaHupI) | [Code](../practice/median_finder.py) |

## 3. K-way merge

**Use it when:** Several already-sorted sequences must be combined into one
sorted sequence without scanning every source at each step.

Put the first unprocessed item from each sorted source into a min-heap. Each
pop gives the next globally smallest item; then add the next item from that
source.

- Video: [Merge K Sorted Lists](https://www.youtube.com/watch?v=q5a5OiGbT6Q) — NeetCode

```python
import heapq

heap = []
for source_index, values in enumerate(sorted_lists):
    if values:
        heapq.heappush(heap, (values[0], source_index, 0))

while heap:
    value, source_index, item_index = heapq.heappop(heap)
    record(value)
    next_index = item_index + 1
    if next_index < len(sorted_lists[source_index]):
        next_value = sorted_lists[source_index][next_index]
        heapq.heappush(heap, (next_value, source_index, next_index))
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Merge K Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) (NC150) | Hard | O(N log k) | O(k) | [Merge K Sorted Lists](https://www.youtube.com/watch?v=q5a5OiGbT6Q) |  |

Here, `N` is the total number of nodes and `k` is the number of lists.
