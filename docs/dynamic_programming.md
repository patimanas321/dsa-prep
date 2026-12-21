# Dynamic Programming

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 2 | 17 | 0 |

DP is a technique, not a data structure. Define a state for a smaller
subproblem, write how it depends on earlier states, and store results so each
state is solved once. Time bounds include work to produce results; extra-space
bounds exclude returned output.

## 1. Top-down memoization and bottom-up tabulation

**Use it when:** Different choices lead to the same smaller states, and each
state's answer can be reused to build the final answer.

Start with a recursive state. Memoization caches its result; tabulation computes
the same states in dependency order.

- Video: [Dynamic Programming Introduction](https://www.youtube.com/watch?v=nqowUJzG-iM) — Aditya Verma

```python
from functools import cache

@cache
def solve(state):
    if is_base_case(state):
        return base_value
    return combine(solve(next_state) for next_state in transitions(state))
```

Before creating a table, list the values that change between recursive calls;
those values determine the DP dimensions.

## 2. One-dimensional DP

**Use it when:** The answer at each position depends on a small number of
previous positions, such as counting ways or minimizing cost.

Use one index when the subproblem is determined by one position. If the current
state depends only on a few previous states, keep just those values.

- Video: [House Robber](https://www.youtube.com/watch?v=73r3KWiEvyk) — NeetCode

```python
previous_two = base_two
previous_one = base_one
for value in values:
    current = transition(value, previous_one, previous_two)
    previous_two, previous_one = previous_one, current
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) (NC150) | Easy | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=Y0lT9Fck7qI) | [Code](../practice/climbing_stairs.py) |
| [Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) (NC150) | Easy | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=ktmzAZWkEZ0) |  |
| [House Robber](https://leetcode.com/problems/house-robber/) (NC150) | Medium | O(n) | O(1) | [House Robber](https://www.youtube.com/watch?v=73r3KWiEvyk) |  |
| [House Robber II](https://leetcode.com/problems/house-robber-ii/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=rWAJCfYYOvM) |  |
| [Coin Change](https://leetcode.com/problems/coin-change/) (NC150) | Medium | O(amount * number of coins) | O(amount) | [NeetCode](https://www.youtube.com/watch?v=H9bfqozjoqs) | [Code](../practice/coin_change.py) |
| [Decode Ways](https://leetcode.com/problems/decode-ways/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=6aEyTjOwlJU) | [Code](../practice/decode_ways.py) |
| [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=lXVy6YWFcRM) |  |
| [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) (NC150) | Medium | O(n log n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=cjWnW0hdF1Y) | [Code](../practice/longest_increasing_subsequence.py) |

## 3. Grid DP

**Use it when:** You count paths or optimize a cost while moving through a grid
with transitions from neighboring cells.

Use one state per cell. Each cell's value is combined from its allowed
predecessor cells; process rows and columns in dependency order.
The rolling-array version below uses O(cols) space; use the shorter grid
dimension for the array when the recurrence allows it.

- Video: [Unique Paths](https://www.youtube.com/watch?v=IlEsdxuD4lY) — NeetCode

```python
dp = [unreachable] * cols
for row in range(rows):
    for col in range(cols):
        if row == 0 and col == 0:
            dp[col] = base_value
        else:
            from_above = dp[col]
            from_left = dp[col - 1] if col > 0 else unreachable
            dp[col] = transition(from_above, from_left, row, col)
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Unique Paths](https://leetcode.com/problems/unique-paths/) (NC150) | Medium | O(rows * cols) | O(min(rows, cols)) | [Unique Paths](https://www.youtube.com/watch?v=IlEsdxuD4lY) |  |
| [Unique Paths II](https://leetcode.com/problems/unique-paths-ii/) | Medium | O(rows * cols) | O(min(rows, cols)) | [NeetCodeIO](https://www.youtube.com/watch?v=d3UOz7zdE4I) |  |
| [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | Medium | O(rows * cols) | O(min(rows, cols)) | [NeetCode](https://www.youtube.com/watch?v=pGMsrvt0fpk) |  |

## 4. Knapsack and subset-sum DP

**Use it when:** You choose items to reach a target or stay within a capacity,
and choices have limits on how often they can be used.

Track which totals are achievable. For 0/1 choices, iterate totals downward so
each input item is used at most once.

- Video: [0/1 Knapsack: Top-Down DP](https://www.youtube.com/watch?v=ntCGbPMeqgg) — Aditya Verma

```python
possible = [False] * (target + 1)
possible[0] = True
for value in values:
    for total in range(target, value - 1, -1):
        possible[total] |= possible[total - value]
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) (NC150) | Medium | O(n * target) | O(target) | [NeetCode](https://www.youtube.com/watch?v=IsvocB5BJhw) |  |

## 5. DP on strings and subsequences

**Use it when:** A string problem asks about segmentation, subsequences, edits,
or matches whose answers depend on positions in one or two strings.

String DP often needs one index per string. Define what each prefix or suffix
means, then write transitions for matching and non-matching characters.

- Videos: [Longest Common Subsequence](https://www.youtube.com/watch?v=Ua0GhsJSlWM) — NeetCode;
  [LCS Top-Down DP](https://www.youtube.com/watch?v=hR3s9rGlMTU) — Aditya Verma

```text
if first[i - 1] == second[j - 1]:
    dp[i][j] = dp[i - 1][j - 1] + 1
else:
    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Word Break](https://leetcode.com/problems/word-break/) (NC150) | Medium | O(n * L + S) with a trie | O(n + S) with a trie | [NeetCode](https://www.youtube.com/watch?v=Sx9NNgInc3A) | [Code](../practice/word_break.py) |
| [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) (NC150) | Medium | O(n * m) | O(min(n, m)) | [Longest Common Subsequence](https://www.youtube.com/watch?v=Ua0GhsJSlWM)<br>[LCS Top-Down DP](https://www.youtube.com/watch?v=hR3s9rGlMTU) |  |
| [Edit Distance](https://leetcode.com/problems/edit-distance/) (NC150) | Medium | O(n * m) | O(min(n, m)) | [NeetCode](https://www.youtube.com/watch?v=XYi2-LPrwm4) |  |
| [Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=I7j0F7AHpb8) |  |
| [Coin Change II](https://leetcode.com/problems/coin-change-ii/) (NC150) | Medium | O(amount * number of coins) | O(amount) | [Destination Engineer (Formally Destination FAANG)](https://www.youtube.com/watch?v=khIBdTrRggk) |  |
| [Target Sum](https://leetcode.com/problems/target-sum/) (NC150) | Medium | O(n * sum) | O(sum) | [NeetCode](https://www.youtube.com/watch?v=g0npyaQtAQM) |  |
| [Interleaving String](https://leetcode.com/problems/interleaving-string/) (NC150) | Medium | O(n * m) | O(min(n, m)) | [Tushar Roy - Coding Made Simple](https://www.youtube.com/watch?v=ih2OZ9-M3OM) |  |

The Word Break dictionary-scan DP takes O(n * N * L) time and O(n) DP space.
