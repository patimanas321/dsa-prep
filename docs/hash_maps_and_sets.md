# Hash Maps and Sets

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 3 | 5 | 0 |

A hash map stores key-value pairs; a set stores unique keys. Membership and
lookup are O(1) on average, with O(n) worst cases. Time bounds include work to
produce results; extra-space bounds exclude returned output.

## 1. Membership and complement lookup

**Use it when:** You need to find a matching value, such as a pair summing to a
target, without repeatedly scanning earlier elements.

Remember values already seen so each new value can be checked in one lookup.

- Video: [Two Sum](https://www.youtube.com/watch?v=KLlXCFG5TnA) — NeetCode

```python
seen = set()
for value in values:
    if value in seen:
        return True
    seen.add(value)
```

For pair-sum problems, look up the complement before storing the current value.

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Two Sum](https://leetcode.com/problems/two-sum/) (NC150) | Easy | O(n) expected | O(n) | [Two Sum](https://www.youtube.com/watch?v=KLlXCFG5TnA) | [Code](../practice/two_sum.py) |
| [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) (NC150) | Easy | O(n) expected | O(n) | [NeetCode](https://www.youtube.com/watch?v=3OamzN90kPg) |  |
| [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) (NC150) | Medium | O(n) expected | O(n) | [NeetCode](https://www.youtube.com/watch?v=P6RZZMu_maU) | [Code](../practice/longest_consecutive_sequence.py) |
| [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) (NC150) | Medium | O(1) for the fixed 9x9 board | O(1) | [NeetCode](https://www.youtube.com/watch?v=TjFXEUCMqI8) |  |

## 2. Frequency maps

**Use it when:** The answer depends on how many times values or characters
occur, or whether two collections have matching counts.

Count occurrences when the answer depends on how often each value or character
appears.

- Video: [Valid Anagram](https://www.youtube.com/watch?v=9UtInBqnCgA) — NeetCode

```python
counts = {}
for value in values:
    counts[value] = counts.get(value, 0) + 1
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Ransom Note](https://leetcode.com/problems/ransom-note/) | Easy | O(n + m) | O(1) for a fixed alphabet | [Greg Hogg](https://www.youtube.com/watch?v=i3bvxJyUB40) |  |

String anagram practice is in [Strings](strings.md); heap-based top-K practice
is in [Heaps and Priority Queues](heaps_and_priority_queues.md).
For Ransom Note, `n` and `m` are the two input string lengths.

## 3. Grouping by a canonical key

**Use it when:** Different inputs should be grouped by an equivalence rule,
such as strings that contain the same characters.

Convert each item to a stable signature so equivalent items share one map
entry.

- Video: [Group Anagrams](https://www.youtube.com/watch?v=vzdNOK2oB2E) — NeetCode

```python
groups = {}
for word in words:
    key = tuple(character_counts(word))
    groups.setdefault(key, []).append(word)
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Group Anagrams](https://leetcode.com/problems/group-anagrams/) (NC150) | Medium | O(N * K) | O(N) signature metadata | [Group Anagrams](https://www.youtube.com/watch?v=vzdNOK2oB2E) | [Code](../practice/group_anagrams.py) |

## 4. Prefix-sum frequencies

**Use it when:** You need to count contiguous ranges with a target sum,
especially when values can be negative.

Store how often a prefix value has appeared to count earlier positions that
form a target range with the current prefix.

- Video: [Subarray Sum Equals K](https://www.youtube.com/watch?v=fFVZt-6sgyo) — NeetCode

```python
counts = {0: 1}
prefix_sum = answer = 0
for value in nums:
    prefix_sum += value
    answer += counts.get(prefix_sum - target, 0)
    counts[prefix_sum] = counts.get(prefix_sum, 0) + 1
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium | O(n) expected | O(n) | [Subarray Sum Equals K](https://www.youtube.com/watch?v=fFVZt-6sgyo) |  |

## 5. Hash map plus linked list

**Use it when:** A cache needs fast lookup by key as well as constant-time
reordering or eviction.

Combine fast key lookup with a doubly linked list when items also need to be
reordered or evicted in O(1).

- Video: [LRU Cache](https://www.youtube.com/watch?v=7ABFKPK2hD4) — NeetCode

```text
node = nodes_by_key[key]
detach(node)
attach_after_head(node)
```

On insertion, add the new node after the head and store it in the map. If the
capacity is exceeded, remove the node before the tail and delete its map entry.

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [LRU Cache](https://leetcode.com/problems/lru-cache/) (NC150) | Medium | O(1) expected per operation | O(capacity) | [LRU Cache](https://www.youtube.com/watch?v=7ABFKPK2hD4) | [Code](../practice/lru_cache.py) |
