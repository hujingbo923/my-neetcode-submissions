class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        l, r = 0, 0
        n = len(fruits)
        ans = 0
        cnt = defaultdict(int)
        for r in range(n):
            cnt[fruits[r]] += 1
            while len(cnt) > 2:
                cnt[fruits[l]] -= 1
                if cnt[fruits[l]] == 0:
                    del cnt[fruits[l]]
                l += 1
            ans = max(ans, r - l + 1)
        return ans
