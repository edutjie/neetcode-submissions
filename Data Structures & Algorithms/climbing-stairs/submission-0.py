class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0]*n
        for i in range(n):
            for j in [1, 2]:
                if i+1-j > 0:
                    dp[i] += dp[i-j]
                elif i+1-j == 0:
                    dp[i] += 1
        return dp[-1]