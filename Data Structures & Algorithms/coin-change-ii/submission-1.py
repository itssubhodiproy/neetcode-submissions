class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        memo = {}
        def rec(i, amount):
            if amount == 0:
                return 1
            if i == n:
                return 0
            if (i, amount) in memo:
                return memo[(i, amount)]
            if coins[i] > amount:
                memo[(i, amount)] = rec(i+1, amount)
            else:
                memo[(i, amount)] = rec(i, amount-coins[i]) + rec(i+1, amount)
            return memo[(i, amount)]
        return rec(0, amount)