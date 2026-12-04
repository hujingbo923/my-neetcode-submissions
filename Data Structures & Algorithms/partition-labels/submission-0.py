class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        count = Counter(s)
        n = len(s)
        l, r = 0, 0
        ans = []
        flag = False
        for r in range(n):
            count[s[r]] -= 1
            if count[s[r]] == 0:
                for j in range(l, r + 1):
                    if count[s[j]] != 0:
                        flag = False
                        break
                    flag = True
                if flag:
                    ans.append(r - l + 1)
                    l = r + 1
        return ans
