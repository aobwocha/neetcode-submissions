class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        dp = [False] * (n + 1)
        dp[-1] = True

        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n + 1):
                curWord = s[i : j]

                for word in wordDict:
                    if word == curWord:
                        dp[i] = dp[i + len(word)]
                        break
                
                if dp[i]: break
                
        
        return dp[0]
            