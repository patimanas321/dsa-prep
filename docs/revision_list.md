# High-Priority Interview Revision List

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 6 | 37 | 4 |

This is a selective, cross-category checklist for commonly asked problems
that look similar by wording or input but need different approaches. This
checklist is separate from the numbered master list. Read the cue, then open
the problem and solve it.

Each problem has its own row with difficulty, a recall cue, a YouTube link, and
a local file when one exists. A linked file may be an unfinished practice
template.

## 1. Sequences, substrings, and subsequences

Subarrays and substrings are contiguous. A subsequence keeps relative order
but may skip elements. A subset has no order; a permutation's order matters.

### Sequence names and order

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Input order is irrelevant; use a set and start a run only when its predecessor is absent. | [Video](https://www.youtube.com/watch?v=P6RZZMu_maU) | [Open](../practice/longest_consecutive_sequence.py) |
| Medium | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | Preserve input order, but values may have gaps; use subsequence DP or the O(n log n) tails approach. | [Video](https://www.youtube.com/watch?v=cjWnW0hdF1Y) | [Open](../practice/longest_increasing_subsequence.py) |
| Medium | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Find the longest sequence shared by two strings, preserving order in each but allowing gaps. | [Video](https://www.youtube.com/watch?v=Ua0GhsJSlWM) | — |

### Substring variants

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Maintain a valid window of unique characters; move the left edge past a repeated character. | [Video](https://www.youtube.com/watch?v=wiGpQwVHdE0) | [Open](../practice/longest_substring_without_repeating_characters.py) |
| Medium | [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | A window is valid when its length minus its most frequent character count is at most `k`. | [Video](https://www.youtube.com/watch?v=gqXU1UyA8pk) | — |
| Medium | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | Find the longest contiguous palindrome by expanding around each possible center. | [Video](https://www.youtube.com/watch?v=XYQecbcd6_c) | — |

## 2. Contiguous subarrays

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Easy | [Max Sum Subarray of Size K](https://www.geeksforgeeks.org/problems/max-sum-subarray-of-size-k5313/1) | The length is fixed; maintain one rolling sum and subtract the value leaving the window. | [Video](https://www.youtube.com/watch?v=rGl2Z6fuAas) | — |
| Medium | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | For positive values, expand until the target is met, then shrink to minimize the window. | [Video](https://www.youtube.com/watch?v=aYqYMIqZx5s) | — |
| Medium | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Count earlier prefix sums equal to `current_prefix - k`; this works with negative values too. | [Video](https://www.youtube.com/watch?v=fFVZt-6sgyo) | — |
| Medium | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Kadane's transition: extend the current sum or start a new subarray at this value. | [Video](https://www.youtube.com/watch?v=5WZl3MMT0Eg) | [Open](../practice/maximum_subarray.py) |

## 3. Pair sums and two pointers

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Easy | [Two Sum](https://leetcode.com/problems/two-sum/) | For unsorted input, look up each value's complement among previously seen values. | [Video](https://www.youtube.com/watch?v=KLlXCFG5TnA) | [Open](../practice/two_sum.py) |
| Medium | [Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Sorted input enables two pointers that move inward according to the current sum. | [Video](https://www.youtube.com/watch?v=cQ1Oz4ckceM) | [Open](../practice/two_sum_ii.py) |
| Medium | [3Sum](https://leetcode.com/problems/3sum/) | Sort, fix one value, then use two pointers and skip duplicates. | [Video](https://www.youtube.com/watch?v=jzZsG8n2R9A) | [Open](../practice/three_sum.py) |
| Medium | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Area is limited by the shorter wall; move that side while shrinking the width. | [Video](https://www.youtube.com/watch?v=UuiTKBwPgAo) | [Open](../practice/container_with_most_water.py) |
| Hard | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Water at each position depends on the highest boundaries on both sides; do not use the container-area formula. | [Video](https://www.youtube.com/watch?v=ZI2z5pq0TqA) | [Open](../practice/trapping_rain_water.py) |

## 4. Backtracking choices

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Subsets](https://leetcode.com/problems/subsets/) | At each index, choose or skip the value; advance the start index so combinations are not reordered. | [Video](https://www.youtube.com/watch?v=REOH22Xwdkk) | [Open](../practice/subsets.py) |
| Medium | [Combination Sum](https://leetcode.com/problems/combination-sum/) | A candidate may be reused, so recurse from its current index after choosing it. | [Video](https://www.youtube.com/watch?v=GBKI9VSKdGg) | — |
| Medium | [Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) | Each candidate may be used once; advance the index and skip same-depth duplicates. | [Video](https://www.youtube.com/watch?v=FOyRpNUSFeA) | — |
| Medium | [Permutations](https://leetcode.com/problems/permutations/) | Order matters; build each result by choosing an unused value at every position. | [Video](https://www.youtube.com/watch?v=FZe0UqISmUw) | [Open](../practice/permutations.py) |

## 5. Monotonic stacks and deques

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Car Fleet](https://leetcode.com/problems/car-fleet/) | Sort cars by position toward the target and compute arrival times; a new fleet forms only if it arrives later than the fleet ahead. | [Video](https://www.youtube.com/watch?v=Pr6T-3yB9RM) | — |
| Medium | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Keep unresolved indices in a decreasing stack; a warmer day resolves entries popped from the top. | [Video](https://www.youtube.com/watch?v=cTBiBSnjO3c) | — |
| Hard | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Find each bar's nearest smaller boundaries to determine its widest possible rectangle. | [Video](https://www.youtube.com/watch?v=J2X70jj_I1o) | — |
| Hard | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Keep candidate indices in a decreasing deque; expire old indices at the front and remove weaker values from the back. | [Video](https://www.youtube.com/watch?v=xFJXtB5vSmM) | — |

## 6. Intervals and scheduling

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Sort by start and combine every interval that overlaps the current merged range. | [Video](https://www.youtube.com/watch?v=44H3cEC2fFM) | — |
| Medium | [Insert Interval](https://leetcode.com/problems/insert-interval/) | Append earlier intervals, merge overlaps into the new interval, then append the rest. | [Video](https://www.youtube.com/watch?v=A8NUOmlwOlM) | — |
| Medium | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Sort by end time and greedily keep the interval that leaves the most room. | [Video](https://www.youtube.com/watch?v=nONCGxWoUfM) | — |

## 7. Linked-list pointers

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Easy | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Rewire one link at a time using previous, current, and next pointers. | [Video](https://www.youtube.com/watch?v=G0_I-ZF0S38) | — |
| Medium | [Reverse Linked List II](https://leetcode.com/problems/reverse-linked-list-ii/) | Reverse only the requested range and reconnect both ends to the untouched list. | [Video](https://www.youtube.com/watch?v=RF_M9tX4Eag) | — |
| Medium | [Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | After fast and slow pointers meet, reset one to the head; advancing both one step finds the cycle entrance. | [Video](https://www.youtube.com/watch?v=pfA0VuvwpVg) | — |
| Medium | [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | Treat each value as the next array index and detect the resulting cycle without modifying the array. | [Video](https://www.youtube.com/watch?v=wjYnzkAhcNk) | — |

## 8. Trees and graphs

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Easy | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Return subtree height while separately updating the best path through each node. | [Video](https://www.youtube.com/watch?v=K81C31ytOZE) | [Open](../practice/diameter_of_binary_tree.py) |
| Easy | [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | Compute heights bottom-up and propagate failure instead of recalculating subtree heights. | [Video](https://www.youtube.com/watch?v=QfJsau0ItOY) | — |
| Medium | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Topologically sort prerequisite edges; a cycle means not all courses can be processed. | [Video](https://www.youtube.com/watch?v=Akt3glAwyfY) | [Open](../practice/topological_sort.py) |
| Medium | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Use Dijkstra with a min-heap for nonnegative edge weights. | [Video](https://www.youtube.com/watch?v=EaphyqKU4PQ) | — |

## 9. Binary-search variants

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Identify which half is sorted, then decide whether the target lies within it. | [Video](https://www.youtube.com/watch?v=U8XENwh8Oy8) | [Open](../practice/search_in_rotated_sorted_array.py) |
| Medium | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | Compare the midpoint with the right boundary to keep the half containing the rotation point. | [Video](https://www.youtube.com/watch?v=nIVW4P8b1VA) | — |

## 10. Dynamic-programming states

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Decode Ways](https://leetcode.com/problems/decode-ways/) | At each position, add ways from a valid one-digit choice and a valid 10-to-26 pair. | [Video](https://www.youtube.com/watch?v=6aEyTjOwlJU) | [Open](../practice/decode_ways.py) |
| Medium | [Coin Change](https://leetcode.com/problems/coin-change/) | Minimize coin count; each amount stores the fewest coins needed so far. | [Video](https://www.youtube.com/watch?v=H9bfqozjoqs) | [Open](../practice/coin_change.py) |
| Medium | [Coin Change II](https://leetcode.com/problems/coin-change-ii/) | Count combinations, not minimum coins; process coins outside the amount loop to avoid counting orders separately. | [Video](https://www.youtube.com/watch?v=khIBdTrRggk) | — |

## 11. Greedy choices

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Jump Game](https://leetcode.com/problems/jump-game/) | Track the farthest reachable index; the question is reachability, not jump count. | [Video](https://www.youtube.com/watch?v=Yan0cv2cLy8) | — |
| Medium | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Treat each reachable range like a BFS level and count when extending to the next range. | [Video](https://www.youtube.com/watch?v=dJ7sWiOoK7g) | — |
| Medium | [Gas Station](https://leetcode.com/problems/gas-station/) | A route exists if total gas covers total cost; reset the candidate start when the running fuel goes negative. Unlike Jump Game, use net fuel and a reset invariant. | [Video](https://www.youtube.com/watch?v=lJwbPZGo05A) | — |

## 12. Heaps

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Keep a min-heap of size `k`; its root is the kth largest retained value. | [Video](https://www.youtube.com/watch?v=XEmy13g1Qxc) | [Open](../practice/kth_largest_element.py) |
| Medium | [Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/) | Count words, then order by descending frequency and lexicographically for ties. | [Video](https://www.youtube.com/watch?v=x9MGKyY7GqU) | [Open](../practice/top_k_frequent_words.py) |

## 13. Cache and data-structure design

| Difficulty | Question | Recall cue | YouTube | Local file |
| --- | --- | --- | --- | --- |
| Medium | [LRU Cache](https://leetcode.com/problems/lru-cache/) | Combine a key map with a doubly linked list for O(1) lookup, recency updates, and eviction. | [Video](https://www.youtube.com/watch?v=7ABFKPK2hD4) | [Open](../practice/lru_cache.py) |
| Hard | [LFU Cache](https://leetcode.com/problems/lfu-cache/) | Track frequency buckets and recency within each bucket; eviction is by frequency first, unlike LRU. | [Video](https://www.youtube.com/watch?v=bLEIHn-DgoA) | [Open](../practice/lfu_cache.py) |
| Easy | [Implement Queue Using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Transfer items to the output stack only when it is empty; each item moves at most once in each direction. | [Video](https://www.youtube.com/watch?v=eanwa3ht3YQ) | [Open](../practice/implement_queue_using_stacks.py) |

## Category coverage

All 14 master-list categories were considered. Bit Manipulation has no
high-priority look-alike pair in the current list, so it is intentionally
omitted rather than padded with unrelated questions.

| Master-list category | Revision groups |
| --- | --- |
| Arrays | 1, 2, 3, 9, 11 |
| Strings | 1 |
| Stacks | 5, 13 |
| Hash Maps and Sets | 1, 2, 3, 13 |
| Queues and Deques | 5, 13 |
| Linked Lists | 7 |
| Trees and BSTs | 8 |
| Heaps and Priority Queues | 12 |
| Graphs | 8 |
| Dynamic Programming | 1, 10 |
| Backtracking | 4 |
| Greedy Algorithms | 6, 11 |
| Bit Manipulation | Considered; no high-priority look-alike pair selected |
| Miscellaneous | 13 (LFU); other problems considered lower priority after trimming |
