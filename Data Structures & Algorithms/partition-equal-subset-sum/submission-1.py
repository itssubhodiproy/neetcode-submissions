class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        total_sum = sum(nums)
        if total_sum%2!=0:
            return False

        target = total_sum // 2
        n = len(nums)

        def rec(target, i):
            if target==0:
                return True
            if i==n:
                return False
            if nums[i] > target:
                return rec(target, i+1)
            return rec(target-nums[i], i+1) or rec(target, i+1)
        
        return rec(target, 0)
        