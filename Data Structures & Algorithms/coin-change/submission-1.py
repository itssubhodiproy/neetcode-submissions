class Solution:
    def coinChange(self, coin: List[int], amount: int) -> int:
        n = len(coin)
        dp = [[-1] * n for _ in range(amount + 1)]

        def rec(amount, i):
            if amount == 0:
                return 0
            if i == n:
                return float('inf')
            if dp[amount][i] != -1:
                return dp[amount][i]
            if coin[i] > amount:
                dp[amount][i] = rec(amount, i + 1)
                return dp[amount][i]

            # taking
            take = 1 + rec(amount - coin[i], i)
            # not taking
            not_take = rec(amount, i + 1)

            dp[amount][i] = min(take, not_take)
            return dp[amount][i]

        ans = rec(amount, 0)
        return -1 if ans == float('inf') else ans