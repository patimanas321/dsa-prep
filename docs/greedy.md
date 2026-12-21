# Greedy Algorithms

| Easy | Medium | Hard |
| ---: | ---: | ---: |
| 1 | 6 | 0 |

Greedy algorithms make a locally optimal choice and rely on a proof that this
choice can be part of a global optimum. Time bounds include work to produce
results; extra-space bounds exclude returned output.

## 1. Reachability and range expansion

**Use it when:** Each move extends the farthest reachable position, and you
need to determine reachability or the fewest range-expanding moves.

Track the farthest position reachable so far. For minimum jumps, process one
reachable range at a time and extend the next range.

- Video: [Jump Game](https://www.youtube.com/watch?v=Yan0cv2cLy8) — NeetCode

```python
farthest = 0
for index, jump in enumerate(nums):
    if index > farthest:
        return False
    farthest = max(farthest, index + jump)
return True
```

For the minimum-jumps variant, count a jump whenever the current reachable
range ends. This assumes the destination is reachable:

```python
jumps = current_end = farthest = 0
for index in range(len(nums) - 1):
    farthest = max(farthest, index + nums[index])
    if index == current_end:
        jumps += 1
        current_end = farthest
return jumps
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Jump Game](https://leetcode.com/problems/jump-game/) (NC150) | Medium | O(n) | O(1) | [Jump Game](https://www.youtube.com/watch?v=Yan0cv2cLy8) |  |
| [Jump Game II](https://leetcode.com/problems/jump-game-ii/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=dJ7sWiOoK7g) |  |

## 2. Greedy choices with a scan

**Use it when:** A locally optimal choice or reset appears sufficient, and you
can prove it never rules out a better global answer.

Track a compact state, such as a running minimum or balance, and prove that a
local choice or reset cannot block a better answer.

- Video: [Gas Station](https://www.youtube.com/watch?v=lJwbPZGo05A) — NeetCode

For one-transaction stock profit, keep the lowest price seen and the best
profit so far:

```python
minimum_price = float("inf")
best_profit = 0
for price in prices:
    best_profit = max(best_profit, price - minimum_price)
    minimum_price = min(minimum_price, price)
return best_profit
```

For Gas Station, reset the candidate start when the current route balance
becomes negative:

```python
total = current = start = 0
for index, (fuel, expense) in enumerate(zip(gas, costs)):
    balance = fuel - expense
    total += balance
    current += balance
    if current < 0:
        start = index + 1
        current = 0
return start if total >= 0 else -1
```

| Practice problem | Difficulty | Optimal time | Optimal extra space | Solution video | Local file |
| --- | --- | ---: | ---: | --- | --- |
| [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) (NC150) | Easy | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=1pkOgXD63yU) |  |
| [Gas Station](https://leetcode.com/problems/gas-station/) (NC150) | Medium | O(n) | O(1) | [Gas Station](https://www.youtube.com/watch?v=lJwbPZGo05A) |  |
| [Merge Triplets to Form Target Triplet](https://leetcode.com/problems/merge-triplets-to-form-target-triplet/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=kShkQLQZ9K4) |  |
| [Partition Labels](https://leetcode.com/problems/partition-labels/) (NC150) | Medium | O(n) | O(min(n, Sigma)) | [NeetCode](https://www.youtube.com/watch?v=B7m8UmZE-vw) |  |
| [Valid Parenthesis String](https://leetcode.com/problems/valid-parenthesis-string/) (NC150) | Medium | O(n) | O(1) | [NeetCode](https://www.youtube.com/watch?v=QhPdNS143Qg) |  |

The [Maximum Subarray](arrays.md) problem is also part of the selected
NeetCode list and is practiced with Kadane's algorithm in the Arrays guide.
