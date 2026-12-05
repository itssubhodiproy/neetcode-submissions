class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        n = len(stones)
        total_sum = sum(stones)
        target = total_sum//2
        dp = [[-1]*(target+1) for _ in range(n)]
        def rec(i, target):
            if i==n:
                return target
            if target==0:
                return 0
            if dp[i][target]!=-1:
                return dp[i][target]
            if stones[i]>target:
                dp[i][target] = rec(i+1, target)
            else:
                dp[i][target] = min(rec(i+1, target-stones[i]), rec(i+1, target))
            return dp[i][target]
        
        diff = rec(0, target)

        if total_sum%2==0:
            return 2*diff
        else:
            return 2*diff+1
        