class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[-1] = True

        for i in range(len(s), -1, -1):
            if not dp[i]:
                continue
            
            for word in wordDict:
                if len(word) <= i and s[i-len(word): i] == word:
                    dp[i - len(word)] = True
            
        return dp[0]