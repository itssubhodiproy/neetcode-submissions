class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [-1] * n
        def rec(i):
            if i >= n:
                return 0
            if dp[i]!=-1:
                return dp[i]
            dp[i] = min(cost[i] + rec(i+1) , cost[i] + rec(i+2))
            return dp[i]
        
        return min(rec(0), rec(1))