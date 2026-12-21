class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0
        for x in range(1, amount+1):
            for c in coins:
                if x - c >= 0:
                    dp[x] = min(dp[x], dp[x-c] + 1)
        return dp[-1] if dp[amount] != amount+1 else -1