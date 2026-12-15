class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans = []
        my_set = set()
        def backtrack(i, arr):
            if len(arr) == n:
                ans.append(arr.copy())
                return
            for num in nums:
                if num not in my_set:
                    arr.append(num)
                    my_set.add(num)
                    backtrack(i, arr)
                    my_set.remove(num)
                    arr.pop()
        backtrack(0, [])
        return ans
            