# Problem: https://leetcode.com/problems/min-cost-climbing-stairs/
class Solution:
    # Store the minimum cost to reach each step. Time: O(n), space: O(n).
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        dp = [0] * (n + 1)

        dp[0] = cost[0]
        dp[1] = cost[1]

        for i in range(2, n + 1):
            current_cost = cost[i] if i < n else 0
            step1 = dp[i - 1] + current_cost
            step2 = dp[i - 2] + current_cost

            dp[i] = min(step1, step2)

        return dp[n]


class SolutionOptimal:
    # Keep only the previous two costs. Time: O(n), space: O(1).
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        prev2 = cost[0]
        prev1 = cost[1]

        for i in range(2, n + 1):
            current_cost = cost[i] if i < n else 0
            step1 = prev1 + current_cost
            step2 = prev2 + current_cost

            current = min(step1, step2)
            prev2 = prev1
            prev1 = current

        return prev1


if __name__ == "__main__":
    examples = (
        ([10, 15, 20], 15),
        ([1, 100, 1, 1, 1, 100, 1, 1, 100, 1], 6),
    )
    for cost, expected in examples:
        actual = Solution().minCostClimbingStairs(cost)
        print(f"cost={cost}: expected={expected}, actual={actual}")
