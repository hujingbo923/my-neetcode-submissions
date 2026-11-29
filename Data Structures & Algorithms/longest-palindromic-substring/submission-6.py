class Solution:
    def longestPalindrome(self, s: str) -> str:
        lenth = 0
        n = len(s)
        begin = 0
        if n == 1:
            return s
        for i in range(0, n):
            l, r = i, i
            while l >= 0 and r < n and s[l] == s[r]:
                if r - l + 1 >= lenth:
                    lenth = r - l + 1
                    begin = l
                l -= 1
                r += 1

            l, r = i, i + 1
            while l >= 0 and r < n and s[l] == s[r]:
                if r - l + 1 >= lenth:
                    lenth = r - l + 1
                    begin = l
                l -= 1
                r += 1
        return s[begin : begin + lenth]
