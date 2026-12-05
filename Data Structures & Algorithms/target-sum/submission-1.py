class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        memo = {}
        def rec(i,target):
            if i==n:
                if target==0:
                    return 1
                else:
                    return 0
            if (i,target) in memo:
                return memo[(i,target)]

            memo[(i,target)] = rec(i+1,target+nums[i])+rec(i+1,target-nums[i])
            return memo[(i,target)]

        return rec(0,target)
