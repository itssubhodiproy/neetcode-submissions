class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [-1] * n
        
        def rec(i):
            if i >= n:
                return 0
            if dp[i]!=-1:
                return dp[i]
            not_robbing = 0+rec(i+1)
            robbing = nums[i]+rec(i+2)
            dp[i] = max(not_robbing, robbing)
            return dp[i]
        
        return rec(0)