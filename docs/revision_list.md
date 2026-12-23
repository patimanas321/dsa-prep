# High-Priority Interview Revision List

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 5 | 33 | 1 |

This is a compact, cross-category checklist of core problems and contrasting
approaches. It is a subset of the master list, not extra practice. Read the
cue, then open the problem and solve it.

Each problem has its own row with difficulty, a recall cue, a YouTube link, and
a local file when one exists. A linked file may be an unfinished practice
template.

## 1. Sequences, substrings, and subsequences

Subarrays and substrings are contiguous. A subsequence keeps relative order
but may skip elements. A subset has no order; a permutation's order matters.

### Sequence names and order

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Input order is irrelevant; use a set and start a run only when its predecessor is absent. | [NeetCode](https://www.youtube.com/watch?v=P6RZZMu_maU) | [Code](../practice/longest_consecutive_sequence.py) |
| Medium | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | Preserve input order, but values may have gaps; use subsequence DP or the O(n log n) tails approach. | [NeetCode](https://www.youtube.com/watch?v=cjWnW0hdF1Y) | [Code](../practice/longest_increasing_subsequence.py) |
| Medium | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Find the longest sequence shared by two strings, preserving order in each but allowing gaps. | [NeetCode](https://www.youtube.com/watch?v=Ua0GhsJSlWM) | — |

### Substring variants

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Maintain a valid window of unique characters; move the left edge past a repeated character. | [NeetCode](https://www.youtube.com/watch?v=wiGpQwVHdE0) | [Code](../practice/longest_substring_without_repeating_characters.py) |

## 2. Contiguous subarrays

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Easy | [Max Sum Subarray of Size K](https://www.geeksforgeeks.org/problems/max-sum-subarray-of-size-k5313/1) | The length is fixed; maintain one rolling sum and subtract the value leaving the window. | [Aditya Verma](https://www.youtube.com/watch?v=KtpqeN0Goro) | [Code](../practice/max_sum_subarray_of_size_k.py) |
| Medium | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Count earlier prefix sums equal to `current_prefix - k`; this works with negative values too. | [NeetCode](https://www.youtube.com/watch?v=fFVZt-6sgyo) | — |
| Medium | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Kadane's transition: extend the current sum or start a new subarray at this value. | [NeetCode](https://www.youtube.com/watch?v=5WZl3MMT0Eg) | [Code](../practice/maximum_subarray.py) |

## 3. Pair sums and two pointers

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Easy | [Two Sum](https://leetcode.com/problems/two-sum/) | For unsorted input, look up each value's complement among previously seen values. | [NeetCode](https://www.youtube.com/watch?v=KLlXCFG5TnA) | [Code](../practice/two_sum.py) |
| Medium | [Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Sorted input enables two pointers that move inward according to the current sum. | [NeetCode](https://www.youtube.com/watch?v=cQ1Oz4ckceM) | [Code](../practice/two_sum_ii.py) |
| Medium | [3Sum](https://leetcode.com/problems/3sum/) | Sort, fix one value, then use two pointers and skip duplicates. | [NeetCode](https://www.youtube.com/watch?v=jzZsG8n2R9A) | [Code](../practice/three_sum.py) |
| Hard | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Water at each position depends on the highest boundaries on both sides; do not use the container-area formula. | [NeetCode](https://www.youtube.com/watch?v=ZI2z5pq0TqA) | [Code](../practice/trapping_rain_water.py) |

## 4. Backtracking choices

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Subsets](https://leetcode.com/problems/subsets/) | At each index, choose or skip the value; advance the start index so combinations are not reordered. | [NeetCode](https://www.youtube.com/watch?v=REOH22Xwdkk) | [Code](../practice/subsets.py) |
| Medium | [Combination Sum](https://leetcode.com/problems/combination-sum/) | A candidate may be reused, so recurse from its current index after choosing it. | [NeetCode](https://www.youtube.com/watch?v=GBKI9VSKdGg) | — |
| Medium | [Permutations](https://leetcode.com/problems/permutations/) | Order matters; build each result by choosing an unused value at every position. | [NeetCode](https://www.youtube.com/watch?v=FZe0UqISmUw) | [Code](../practice/permutations.py) |

## 5. Monotonic stacks

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Keep unresolved indices in a decreasing stack; a warmer day resolves entries popped from the top. | [NeetCode](https://www.youtube.com/watch?v=cTBiBSnjO3c) | — |

## 6. Intervals and scheduling

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Sort by start and combine every interval that overlaps the current merged range. | [NeetCode](https://www.youtube.com/watch?v=44H3cEC2fFM) | [Code](../practice/merge_intervals.py) |
| Medium | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Sort by end time and greedily keep the interval that leaves the most room. | [NeetCode](https://www.youtube.com/watch?v=nONCGxWoUfM) | [Code](../practice/non_overlapping_intervals.py) |

## 7. Linked-list pointers

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Easy | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Rewire one link at a time using previous, current, and next pointers. | [NeetCode](https://www.youtube.com/watch?v=G0_I-ZF0S38) | — |
| Medium | [Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | After fast and slow pointers meet, reset one to the head; advancing both one step finds the cycle entrance. | [Video](https://www.youtube.com/watch?v=pfA0VuvwpVg) | — |
| Medium | [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | Treat each value as the next array index and detect the resulting cycle without modifying the array. | [NeetCode](https://www.youtube.com/watch?v=wjYnzkAhcNk) | — |

## 8. Trees and graphs

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Easy | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Return subtree height while separately updating the best path through each node. | [NeetCode](https://www.youtube.com/watch?v=K81C31ytOZE) | [Code](../practice/diameter_of_binary_tree.py) |
| Medium | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Start DFS or BFS at each unvisited land cell; each traversal marks one connected component. | [NeetCode](https://www.youtube.com/watch?v=pV2kpPD66nE) | [Code](../practice/number_of_islands.py) |
| Medium | [Delete Node in a BST](https://leetcode.com/problems/delete-node-in-a-bst/) | Search by key; for two children, replace with the inorder successor and remove that successor from the right subtree. | [Video](https://www.youtube.com/watch?v=LFzAoJJt92M) | [Code](../practice/delete_node_in_a_bst.py) |
| Medium | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Topologically sort prerequisite edges; a cycle means not all courses can be processed. | [NeetCode](https://www.youtube.com/watch?v=Akt3glAwyfY) | [Code](../practice/topological_sort.py) |
| Medium | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Use Dijkstra with a min-heap for nonnegative edge weights. | [NeetCode](https://www.youtube.com/watch?v=EaphyqKU4PQ) | — |

## 9. Binary-search variants

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Identify which half is sorted, then decide whether the target lies within it. | [NeetCode](https://www.youtube.com/watch?v=U8XENwh8Oy8) | [Code](../practice/search_in_rotated_sorted_array.py) |
| Medium | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | Compare the midpoint with the right boundary to keep the half containing the rotation point. | [NeetCode](https://www.youtube.com/watch?v=nIVW4P8b1VA) | [Code](../practice/find_minimum_in_rotated_sorted_array.py) |
| Medium | [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | Binary-search the smallest speed whose total required hours fit the deadline. | [NeetCode](https://www.youtube.com/watch?v=U2SozAs9RzA) | [Code](../practice/koko_eating_bananas.py) |

## 10. Dynamic-programming states

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Decode Ways](https://leetcode.com/problems/decode-ways/) | At each position, add ways from a valid one-digit choice and a valid 10-to-26 pair. | [NeetCode](https://www.youtube.com/watch?v=6aEyTjOwlJU) | [Code](../practice/decode_ways.py) |
| Medium | [Coin Change](https://leetcode.com/problems/coin-change/) | Minimize coin count; each amount stores the fewest coins needed so far. | [NeetCode](https://www.youtube.com/watch?v=H9bfqozjoqs) | [Code](../practice/coin_change.py) |
| Medium | [Coin Change II](https://leetcode.com/problems/coin-change-ii/) | Count combinations, not minimum coins; process coins outside the amount loop to avoid counting orders separately. | [Video](https://www.youtube.com/watch?v=khIBdTrRggk) | — |
| Medium | [0/1 Knapsack](https://www.geeksforgeeks.org/problems/0-1-knapsack-problem0945/1) | Maximize value within capacity; iterate capacity downward when each item may be used once. | [Video](https://www.youtube.com/watch?v=ntCGbPMeqgg) | — |
| Medium | [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | For an even total, test whether a subset can reach half the sum using 0/1 choices. | [NeetCode](https://www.youtube.com/watch?v=IsvocB5BJhw) | — |

## 11. Greedy choices

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Jump Game](https://leetcode.com/problems/jump-game/) | Track the farthest reachable index; the question is reachability, not jump count. | [NeetCode](https://www.youtube.com/watch?v=Yan0cv2cLy8) | — |
| Medium | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Treat each reachable range like a BFS level and count when extending to the next range. | [NeetCode](https://www.youtube.com/watch?v=dJ7sWiOoK7g) | — |

## 12. Heaps

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Keep a min-heap of size `k`; its root is the kth largest retained value. | [NeetCode](https://www.youtube.com/watch?v=XEmy13g1Qxc) | [Code](../practice/kth_largest_element.py) |
| Medium | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Count frequencies first, then select the `k` most frequent values with a heap or buckets. | [NeetCode](https://www.youtube.com/watch?v=YPTqKIgVk-k) | — |

## 13. Cache and data-structure design

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [LRU Cache](https://leetcode.com/problems/lru-cache/) | Combine a key map with a doubly linked list for O(1) lookup, recency updates, and eviction. | [NeetCode](https://www.youtube.com/watch?v=7ABFKPK2hD4) | [Code](../practice/lru_cache.py) |
| Easy | [Implement Queue Using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Transfer items to the output stack only when it is empty; each item moves at most once in each direction. | [NeetCode](https://www.youtube.com/watch?v=eanwa3ht3YQ) | [Code](../practice/implement_queue_using_stacks.py) |

## Category coverage

All 14 master-list categories were considered. The checklist is selective,
so some categories have no dedicated revision row.

| Master-list category | Revision groups |
| --- | --- |
| Arrays | 1, 2, 3, 9, 11 |
| Strings | 1 |
| Stacks | 5, 13 |
| Hash Maps and Sets | 1, 2, 3, 13 |
| Queues and Deques | 13 |
| Linked Lists | 7 |
| Trees and BSTs | 8 |
| Heaps and Priority Queues | 12 |
| Graphs | 8 |
| Dynamic Programming | 1, 10 |
| Backtracking | 4 |
| Greedy Algorithms | 6, 11 |
| Bit Manipulation | Considered; no high-priority look-alike pair selected |
| Miscellaneous | Considered; related design questions are in group 13 |
