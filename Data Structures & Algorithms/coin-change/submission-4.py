class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)
        INF = float('inf')
        memo = {}
        def rec(amount, i):
            if amount == 0:
                return 0
            if i==n:
                return INF
            if (amount, i) in memo:
                return memo[(amount, i)]
            if coins[i]>amount:
                memo[(amount, i)] = rec(amount, i+1)
            else:
                memo[(amount, i)] = min(1+rec(amount-coins[i], i), rec(amount, i+1))
            return memo[(amount, i)]
        ans = rec(amount, 0)
        if ans == INF:
            return -1
        else:
            return ans