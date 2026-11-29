class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        ans = [0] * n
        if "1" <= s[0] <= "9":
            ans[0] = 1
        if n == 1:
            return ans[0]
        if s[1] != "0":
            ans[1] += ans[0]
        if s[0] == "1" or (s[0] == "2" and "0" <= s[1] <= "6"):
            ans[1] += 1
        for i in range(2, n):
            if s[i] != "0":
                ans[i] += ans[i - 1]
            if s[i - 1] == "1" or (s[i - 1] == "2" and "0" <= s[i] <= "6"):
                ans[i] += ans[i - 2]
        return ans[n - 1]
