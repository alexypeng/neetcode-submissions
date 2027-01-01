class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = [[0] * 2 for _ in range(len(prices) + 2)]
        # 0 for can buy state, 1 for if holding stock

        for i in range(len(prices) - 1, -1, -1):
            dp[i][0] = max(dp[i+1][0], dp[i+1][1] - prices[i])
            dp[i][1] = max(dp[i+1][1], prices[i] + dp[i+2][0])
        
        return dp[0][0]