class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1] * n  # 初始每个最大上升序列都是1
        dp[n - 1] = 1
        for i in range(n - 1, -1, -1):
            for j in range(i, n):  # 必须倒着找
                if nums[i] < nums[j]:  # 因为不知道后面有多少个，所以双循环
                    dp[i] = max(dp[j] + 1, dp[i])
        return max(dp)
