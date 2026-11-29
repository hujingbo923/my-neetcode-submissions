class Solution:
    def wordBreak(self, s: str, word: List[str]) -> bool:
        map1 = set(word)
        n = len(s)
        dp = [False] * (n + 1)
        dp[0] = True
        for i in range(1, n + 1):
            for j in range(i):
                if s[j:i] in map1 and dp[j]:
                    dp[i] = True
        return dp[n]
