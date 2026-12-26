class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        """
        [1, 2, 4, 5]
        dp = [0, inf, inf, inf, inf, inf, inf, inf , inf]
            []
        amount = 8
        """
        dp = [amount + 10] * (amount + 1)
        dp[0] = 0

        for a in range(1, amount + 1):
            for coin in coins:
                if a - coin >= 0:
                    dp[a] = min(1 + dp[a - coin], dp[a])
        if dp[amount] != amount + 10:
            return dp[amount]
        else:
            return -1

     

                

