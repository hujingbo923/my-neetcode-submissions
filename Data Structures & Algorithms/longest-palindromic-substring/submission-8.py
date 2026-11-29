class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        lenth = 0
        begin = 0
        dp = [[False for _ in range(n)] for _ in range(n)]
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i + 1 <= 3 or dp[i + 1][j - 1] == True):
                    dp[i][j] = True
                    if j - i + 1 >= lenth:
                        begin = i
                        lenth = j - i + 1
        return s[begin : begin + lenth]
