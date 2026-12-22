class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        top = len(cost)
        dp = [-1] * (top + 1)
        dp[0], dp[1] = cost[0], cost[1]
        print(dp)
        for i in range(2, top + 1):
            if i < len(cost):
                curr_cost = cost[i]
            else:
                curr_cost = 0
            dp[i] = min(dp[i-1] + curr_cost, dp[i-2] + curr_cost)
        return dp[-1]