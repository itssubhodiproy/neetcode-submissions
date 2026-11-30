class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n==1:
            return nums[0]
        dp = [-1]*n
        def rec(i, last_idx):
            if i>last_idx:
                return 0
            if dp[i]!=-1:
                return dp[i]
            dp[i] = max(nums[i]+rec(i+2, last_idx), rec(i+1, last_idx))
            return dp[i]
        
        start_at_0 = rec(0, n-2)
        dp = [-1]*n
        start_at_1 = rec(1, n-1)
        return max(start_at_0, start_at_1)