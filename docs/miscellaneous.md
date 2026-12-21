# Miscellaneous Patterns and Topics

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 3 | 9 | 2 |

Counts cover this guide's primary-category questions, excluding related
questions linked from other categories.

This guide groups standalone topics that do not fit under the other categories:
tries, union-find, and math/geometry, alongside advanced and design-oriented
problems. Treat Median of Two Sorted Arrays as an optional stretch problem.

Time bounds include work to produce results; extra-space bounds exclude
returned output.

## 1. Binary search on a partition

**Use it when:** You need a median or order statistic from two sorted arrays
without merging them.

For two sorted arrays, binary-search a partition in the smaller array. Choose
the matching partition in the other array so the left side contains half the
values; adjust until both left-side maxima are no greater than the right-side
minima.

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) (NC150, optional) | Hard | O(log(min(m, n))) | O(1) | [NeetCode](https://www.youtube.com/watch?v=q6IEA26hvXc) |  |

`m` and `n` are the lengths of the two arrays.

## 2. Frequency-aware cache eviction

**Use it when:** A cache must evict the least-frequently used key and break
frequency ties by recency, with fast get and put operations.

LFU eviction needs key-to-value and key-to-frequency maps, plus a
least-to-most-recently-used ordered collection for each frequency. Track the
minimum frequency so eviction removes the least-recently-used key among those
used least often.

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [LFU Cache](https://leetcode.com/problems/lfu-cache/) | Hard | O(1) expected per operation | O(capacity) | [NeetCodeIO](https://www.youtube.com/watch?v=bLEIHn-DgoA) | [Code](../practice/lfu_cache.py) |

## 3. Rate limiting and time-window questions

These approaches solve related but different problems. The examples below are
supplemental practice, not additions to the numbered problem list.

| Approach | How it works | Best fit | Local example |
| --- | --- | --- | --- |
| Per-message cooldown | Store the last accepted time for each message. | A message can be logged only once per cooldown interval. | [Logger Rate Limiter](https://leetcode.com/problems/logger-rate-limiter/); [local solution](../practice/logger_rate_limiter.py) |
| Sliding-window log | Keep accepted request timestamps in a queue per client; expire timestamps outside the rolling window. | Enforce at most N requests in any rolling T seconds. | [Sliding-window implementation](../practice/sliding_window_rate_limiter.py) |
| Token bucket | Refill tokens over time up to a capacity; consume one token per accepted request. | Control sustained rate while allowing bursts up to the bucket capacity. | [Token-bucket implementation](../practice/token_bucket_rate_limiter.py) |

The sliding-window log gives an exact rolling-window limit, while the token
bucket uses constant state and allows a different traffic pattern. They are
not interchangeable. `u` is the number of distinct messages tracked by the
Logger Rate Limiter.

### Related interview questions

| Problem | Connection |
| --- | --- |
| [Logger Rate Limiter](https://leetcode.com/problems/logger-rate-limiter/) (Easy) | Per-message cooldown using last-accepted timestamps; see [local solution](../practice/logger_rate_limiter.py). |
| [Number of Recent Calls](https://leetcode.com/problems/number-of-recent-calls/) (Easy) | Count calls in a rolling time window using a queue. |
| [Design Hit Counter](https://leetcode.com/problems/design-hit-counter/) (Medium) | Count hits in a fixed recent-time window; see [local implementation](../practice/hit_counter.py). |
| [Implement Queue Using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) (Easy) | A related FIFO data-structure exercise, not a rate limiter; see [guide and code](stacks.md#6-implementing-one-structure-using-another). |

## 4. Insert, exact search, and prefix search

**Use it when:** A changing dictionary needs insertion, exact-word lookup, and
prefix lookup across many words.

A trie (prefix tree) stores words by shared prefixes. Follow or create one
child per character, and mark the final node as a complete word so a prefix is
not mistaken for a full word.

- Video: [Implement a Trie: Insert, Search, StartsWith](https://www.youtube.com/watch?v=oobqoCJlHA0) — NeetCode

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False

root = TrieNode()
node = root
for ch in word:
    if ch not in node.children:
        node.children[ch] = TrieNode()
    node = node.children[ch]
node.is_word = True
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Implement Trie](https://leetcode.com/problems/implement-trie-prefix-tree/) (NC150) | Medium | O(L) per operation | O(S) | [Implement Trie: Insert, Search, StartsWith](https://www.youtube.com/watch?v=oobqoCJlHA0) |  |

`S` is the total number of characters inserted; `L` is the query length.

## 5. Wildcard search

**Use it when:** A trie lookup pattern includes characters that can match
multiple possible letters, such as `.` matching any one letter.

When a pattern character can match many children, recursively explore those
branches and stop when one completes the pattern.

- Video: [Design Add and Search Words with Trie DFS](https://www.youtube.com/watch?v=BTf05gs_8iU) — NeetCode

```python
def search(node, pattern, index):
    if index == len(pattern):
        return node.is_word
    if pattern[index] != ".":
        child = node.children.get(pattern[index])
        return child is not None and search(child, pattern, index + 1)
    return any(search(child, pattern, index + 1)
               for child in node.children.values())
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) (NC150) | Medium | O(26^L) worst-case search | O(S) | [Design Add and Search Words with Trie DFS](https://www.youtube.com/watch?v=BTf05gs_8iU) | [Code](../practice/design_add_and_search_words_data_structure.py) |

## 6. Connectivity and component merging

**Use it when:** Connectivity queries arrive as edges are added, and you need
to merge or compare connected components efficiently.

Union-Find keeps track of connected components as pairs of items are joined.
With path compression and union by size or rank, operations are nearly
constant-time: O(alpha(n)) amortized, where alpha is the inverse Ackermann
function.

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

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | Medium | O(n^2 * alpha(n)) | O(n) | [take U forward](https://www.youtube.com/watch?v=ACzkVtewUYA) |  |
| [Accounts Merge](https://leetcode.com/problems/accounts-merge/) | Medium | O(E * alpha(E) + E log E) | O(E) | [NeetCodeIO](https://www.youtube.com/watch?v=6st4IxEF-90) |  |

`E` is the total number of email entries.

## 7. Cycle detection and minimum spanning trees

**Use it when:** You need to detect whether an undirected edge joins already
connected vertices, especially while building a minimum spanning tree.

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

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Redundant Connection](https://leetcode.com/problems/redundant-connection/) (NC150) | Medium | O(n * alpha(n)) | O(n) | [NeetCodeIO](https://www.youtube.com/watch?v=1lNK80tOTfc) |  |
| [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) (NC150) | Medium | O(n^2) with Prim; O(n^2 log n) with Kruskal | O(n) with Prim; O(n^2) with Kruskal | [NeetCode](https://www.youtube.com/watch?v=f7JOBJIC-NA) |  |

## 8. Number properties and cycles

**Use it when:** Repeatedly transforming a number may revisit a previous value,
or the task asks about its digit-based properties.

For iterative number transforms, detect cycles with a set or use Floyd's
slow/fast-pointer method to keep extra space constant.

- Video: [Happy Number](https://www.youtube.com/watch?v=ljz85bxOYJ0) — NeetCode

```python
slow = fast = n
while True:
    slow = transform(slow)
    fast = transform(transform(fast))
    if slow == fast:
        return slow == 1
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Happy Number](https://leetcode.com/problems/happy-number/) (NC150) | Easy | O(log n) | O(1) | [Happy Number](https://www.youtube.com/watch?v=ljz85bxOYJ0) |  |
| [Reverse Integer](https://leetcode.com/problems/reverse-integer/) (NC150) | Medium | O(log n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=HAgLH58IgJQ) |  |

```python
sign = -1 if value < 0 else 1
remaining = abs(value)
reversed_value = 0
while remaining:
    reversed_value = reversed_value * 10 + remaining % 10
    remaining //= 10
reversed_value *= sign
return reversed_value if -(2**31) <= reversed_value < 2**31 else 0
```

## 9. Arithmetic and exponentiation

**Use it when:** The task involves decimal carry operations or a large
exponent, where repeated multiplication would be too slow.

Process digits from right to left when carrying, and use exponentiation by
squaring to reduce the number of multiplications.

- Video: [Pow(x, n)](https://www.youtube.com/watch?v=g9YQyYi4IQQ) — NeetCode

For incrementing a number represented as digits:

```python
for index in range(len(digits) - 1, -1, -1):
    if digits[index] < 9:
        digits[index] += 1
        return digits
    digits[index] = 0
return [1] + digits
```

For multiplying decimal strings, accumulate digit products into shifted
positions:

```python
result = [0] * (len(first) + len(second))
for i in range(len(first) - 1, -1, -1):
    for j in range(len(second) - 1, -1, -1):
        product = int(first[i]) * int(second[j]) + result[i + j + 1]
        result[i + j + 1] = product % 10
        result[i + j] += product // 10
```

For exponentiation by squaring:

```python
result = 1
if exponent < 0:
    base = 1 / base
    exponent = -exponent
while exponent:
    if exponent % 2:
        result *= base
    base *= base
    exponent //= 2
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Plus One](https://leetcode.com/problems/plus-one/) (NC150) | Easy | O(n) | O(1), modifying input | [NeetCode](https://www.youtube.com/watch?v=jIaA8boiG1s) |  |
| [Pow(x, n)](https://leetcode.com/problems/powx-n/) (NC150) | Medium | O(log abs(n)) | O(1) | [Pow(x, n)](https://www.youtube.com/watch?v=g9YQyYi4IQQ) |  |
| [Multiply Strings](https://leetcode.com/problems/multiply-strings/) (NC150) | Medium | O(n * m) | O(n + m) for the temporary digit buffer | [NeetCode](https://www.youtube.com/watch?v=1vZswirL8Y8) |  |

`n` and `m` are the lengths of the input strings.

The matrix geometry problems [Rotate Image](arrays.md),
[Spiral Matrix](arrays.md), and [Set Matrix Zeroes](arrays.md) remain in the
Arrays guide to avoid listing those questions twice.
