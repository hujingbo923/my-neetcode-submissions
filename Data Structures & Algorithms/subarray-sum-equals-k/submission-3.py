class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        cnt = 0
        hashmap = defaultdict(int)
        pre = [0] * (n + 1)

        for i in range(n):
            pre[i + 1] += pre[i] + nums[i]

        for i in pre:
            cnt += hashmap[i - k]
            hashmap[i] += 1  # 先查再加，防止查到自己到自己的空数组
        return cnt
