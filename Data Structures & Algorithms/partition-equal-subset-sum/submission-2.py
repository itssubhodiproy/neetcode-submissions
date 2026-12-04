class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        total_sum = sum(nums)
        if total_sum%2!=0:
            return False

        target = total_sum // 2
        n = len(nums)

        dp = [[-1]*(target+1) for _ in range(n)]

        def rec(target, i):
            if target==0:
                return True
            if i==n:
                return False
            if dp[i][target]!=-1:
                return dp[i][target]
            if nums[i] > target:
                dp[i][target] = rec(target, i+1)
            else:
                dp[i][target] = rec(target-nums[i], i+1) or rec(target, i+1)
            return dp[i][target]
        
        return rec(target, 0)
        