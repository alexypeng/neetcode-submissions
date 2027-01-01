class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m = len(text1)
        n = len(text2)

        dp = [[0] * n for _ in range(m)]

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if i == m - 1 and j == n - 1:
                    if text1[i] == text2[j]:
                        dp[i][j] = 1
                elif i == m - 1:
                    dp[i][j] = dp[i][j+1]
                    if text1[i] == text2[j]:
                        dp[i][j] += 1
                elif j == n - 1:
                    dp[i][j] = dp[i+1][j]
                    if text1[i] == text2[j]:
                        dp[i][j] += 1
                else:
                    dp[i][j] = max(dp[i+1][j], dp[i][j+1])
                    if text1[i] == text2[j]:
                        dp[i][j] += 1
        print(dp)
        return dp[0][0]