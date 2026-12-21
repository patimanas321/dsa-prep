# Dynamic Programming

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 2 | 18 | 0 |

Counts and tables cover core practice; related variants and advanced exercises
are in [optional practice](optional_practice.md).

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

For example, `SolutionRecursive` in Stock Cooldown caches each day and
holding state:

```python
from functools import lru_cache

def maxProfitRecursiveMemoized(self, prices: list[int]) -> int:
    @lru_cache(maxsize=None)
    def recurse(i: int, holding: bool) -> int:
        if i >= len(prices):
            return 0

        wait = recurse(i + 1, holding)

        if holding:
            sell = prices[i] + recurse(i + 2, False)
            return max(wait, sell)
        else:
            buy = -prices[i] + recurse(i + 1, True)
            return max(wait, buy)

    return recurse(0, False)
```

Before creating a table, list the values that change between recursive calls;
those values determine the DP dimensions.

## 2. One-dimensional DP

**Use it when:** One index describes the subproblem, such as a position,
amount, or day, or when a larger DP table can be compressed to one dimension.
A transition may consider several earlier states.

These groups describe the direction used by the local 1D implementations.
Other valid state definitions may use a different direction. The tables list
optimal complexities, which may differ from the local 1D version.

### Forward by position

Build each answer from earlier positions. The local solutions in this and the
next table use 1D DP arrays in `Solution`, with an optimized alternative in
`SolutionOptimal`. Recursive alternatives, where present, are in
`SolutionRecursive` below them.

For example, the 1D Climbing Stairs implementation stores the answer for
each step:

```python
def climbStairs(self, n: int) -> int:
    if n == 0:
        return 1

    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) (NC150) | Easy | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=Y0lT9Fck7qI) | [Code](../practice/climbing_stairs.py) |
| [Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) (NC150) | Easy | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=ktmzAZWkEZ0) | [Code](../practice/min_cost_climbing_stairs.py) |
| [Decode Ways](https://leetcode.com/problems/decode-ways/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=6aEyTjOwlJU) | [Code](../practice/decode_ways.py) |
| [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=lXVy6YWFcRM) | [Code](../practice/maximum_product_subarray.py) |

### Backward by position

Build each answer from later positions that have already been calculated.

- Video: [House Robber](https://www.youtube.com/watch?v=73r3KWiEvyk) — NeetCode

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [House Robber](https://leetcode.com/problems/house-robber/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=73r3KWiEvyk) | [Code](../practice/house_robber.py) |
| [House Robber II](https://leetcode.com/problems/house-robber-ii/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=rWAJCfYYOvM) | [Code](../practice/house_robber_ii.py) |
| [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) (NC150) | Medium | O(n log n) | O(n) | [NeetCode](https://www.youtube.com/watch?v=cjWnW0hdF1Y) | [Code](../practice/longest_increasing_subsequence.py) |
| [Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=I7j0F7AHpb8) | [Code](../practice/best_time_to_buy_and_sell_stock_with_cooldown.py) |

The local O(n^2) LIS DP has one state per position but considers each later
position, so it uses nested loops despite its one-dimensional array.

### Knapsack, subset sum, and coin change

**Use it when:** You choose items to reach a target or stay within a capacity,
and choices have limits on how often they can be used.

These problems can use a 1D array even though the 2D state tracks both the
item and the total. The local solutions put 1D in `Solution` and 2D in
`Solution2D`.

#### Backward by total: use each item once

For 0/1 choices, iterate totals downward so each input item is used at most
once.

- Video: [0/1 Knapsack: Top-Down DP](https://www.youtube.com/watch?v=ntCGbPMeqgg) — Aditya Verma

For example, the 1D Subset Sum implementation explicitly chooses whether to
take or skip each number:

```python
def isSubsetSum(self, arr: list[int], target: int) -> bool:
    dp = [False] * (target + 1)
    dp[0] = True

    for num in arr:
        # Go backwards so this number cannot be used more than once.
        for t in range(target, num - 1, -1):
            skip = dp[t]
            take = dp[t - num]
            dp[t] = take or skip

    return dp[target]
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [0/1 Knapsack](https://www.geeksforgeeks.org/problems/0-1-knapsack-problem0945/1) | Medium | O(n * capacity) with DP | O(capacity) | [Aditya Verma](https://www.youtube.com/watch?v=ntCGbPMeqgg) | [Code](../practice/knapsack.py) |
| [Subset Sum](https://www.geeksforgeeks.org/problems/subset-sum-problem-1611555638/1) | Medium | O(n * target) with DP | O(target) | [Aditya Verma](https://www.youtube.com/watch?v=_gPcYovP7wc) | [Code](../practice/subset_sum.py) |
| [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) (NC150) | Medium | O(n * target) | O(target) | [NeetCode](https://www.youtube.com/watch?v=IsvocB5BJhw) | [Code](../practice/partition_equal_subset_sum.py) |
| [Target Sum](https://leetcode.com/problems/target-sum/) (NC150) | Medium | O(n * sum) | O(sum) | [NeetCode](https://www.youtube.com/watch?v=g0npyaQtAQM) | [Code](../practice/target_sum.py) |

`n` is the number of items; `capacity` and `target` are integer
bounds. For knapsack, maximize value rather than just tracking reachability.
Target Sum can be transformed into a subset-counting problem; zeros double the
number of ways because `+0` and `-0` are distinct choices.

#### Forward by total: allow reuse

The local coin-change solutions build amounts upward, allowing a coin to be
used again. Coin Change loops over amounts first; Coin Change II loops over
coin types first to count combinations rather than orders.

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Coin Change](https://leetcode.com/problems/coin-change/) (NC150) | Medium | O(amount * number of coins) | O(amount) | [NeetCode](https://www.youtube.com/watch?v=H9bfqozjoqs) | [Code](../practice/coin_change.py) |
| [Coin Change II](https://leetcode.com/problems/coin-change-ii/) (NC150) | Medium | O(amount * number of coins) | O(amount) | [Destination Engineer (Formally Destination FAANG)](https://www.youtube.com/watch?v=khIBdTrRggk) | [Code](../practice/coin_change_ii.py) |

## 3. Grid DP

**Use it when:** You count paths or optimize a cost while moving through a grid
with transitions from neighboring cells.

Use one state per cell. Each cell's value is combined from its allowed
predecessor cells; process rows and columns in dependency order.
The local grid solutions use 2D tables. A rolling array can reduce space;
use the shorter grid dimension when the recurrence allows it.

- Video: [Unique Paths](https://www.youtube.com/watch?v=IlEsdxuD4lY) — NeetCode

The local Unique Paths implementation uses a padded grid:

```python
def uniquePaths(self, m: int, n: int) -> int:
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    # Seed above the start so dp[1][1] gets one path; dp[1][0] also works.
    dp[0][1] = 1

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

    return dp[m][n]
```

This implementation uses O(rows * cols) space; the table lists optimal
space when using a rolling array.

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Unique Paths](https://leetcode.com/problems/unique-paths/) (NC150) | Medium | O(rows * cols) | O(min(rows, cols)) | [NeetCode](https://www.youtube.com/watch?v=IlEsdxuD4lY) | [Code](../practice/unique_paths.py) |
| [Unique Paths II](https://leetcode.com/problems/unique-paths-ii/) | Medium | O(rows * cols) | O(min(rows, cols)) | [NeetCode](https://www.youtube.com/watch?v=d3UOz7zdE4I) | [Code](../practice/unique_paths_ii.py) |
| [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | Medium | O(rows * cols) | O(min(rows, cols)) | [NeetCode](https://www.youtube.com/watch?v=pGMsrvt0fpk) | [Code](../practice/minimum_path_sum.py) |

## 4. DP on strings and subsequences

**Use it when:** A string problem asks about segmentation, subsequences, edits,
or matches whose answers depend on positions in one or two strings.

String DP often needs one index per string. Define what each prefix or suffix
means, then write transitions for matching and non-matching characters.

- Videos: [Longest Common Subsequence](https://www.youtube.com/watch?v=Ua0GhsJSlWM) — NeetCode;
  [LCS Top-Down DP](https://www.youtube.com/watch?v=hR3s9rGlMTU) — Aditya Verma

For illustration, the Longest Common Subsequence recurrence is:

```text
if first[i - 1] == second[j - 1]:
    dp[i][j] = dp[i - 1][j - 1] + 1
else:
    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Word Break](https://leetcode.com/problems/word-break/) (NC150) | Medium | O(n * L + S) with a trie | O(n + S) with a trie | [NeetCode](https://www.youtube.com/watch?v=Sx9NNgInc3A) | [Code](../practice/word_break.py) |
| [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) (NC150) | Medium | O(n * m) | O(min(n, m)) | [NeetCode](https://www.youtube.com/watch?v=Ua0GhsJSlWM)<br>[LCS Top-Down DP](https://www.youtube.com/watch?v=hR3s9rGlMTU) |  |
| [Edit Distance](https://leetcode.com/problems/edit-distance/) (NC150) | Medium | O(n * m) | O(min(n, m)) | [NeetCode](https://www.youtube.com/watch?v=XYi2-LPrwm4) |  |

The Word Break dictionary-scan DP takes O(n * N * L) time and O(n) DP space.
For string rows, `n` and `m` are the input string lengths; the space-optimized
rows use rolling DP where possible.

## 5. Interval DP and split points

**Use it when:** A solution for a range can be built by splitting it into
smaller ranges and combining their costs.

For matrix chain multiplication, try every split between the first and last
matrix. Add the optimal costs of the two subchains and the cost of multiplying
their resulting matrices.

Additional exercises for this pattern are in [optional practice](optional_practice.md).

`n` is the number of matrices.

## 6. Minimax decision DP

**Use it when:** Each choice has multiple possible outcomes and you want to
minimize the worst-case cost.

For egg dropping, a drop either breaks the egg or leaves it intact. The
worst-case recurrence takes the larger number of remaining trials, then
chooses the floor that minimizes it. A moves-based DP offers another approach:
track how many floors can be tested with a given number of eggs and moves.

Additional exercises for this pattern are in [optional practice](optional_practice.md).

`k` is the number of eggs and `m` is the answer in moves; the linked video
uses the alternative floor-based recurrence.

## 7. Tree DP

**Use it when:** A result for each subtree can be summarized and combined at
its parent to form a larger path or subtree result.

For a maximum leaf-to-leaf path, return the best downward path from each node
and update a separate best answer when both child subtrees contribute leaves.

Additional exercises for this pattern are in [optional practice](optional_practice.md).

`n` is the number of tree nodes and `h` is the tree height.
