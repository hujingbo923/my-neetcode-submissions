class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        sum1 = 0
        n = len(nums)
        sum1 = sum(nums)
        if sum1 % 2 != 0:
            return False
        sum1 = sum1 // 2
        dp = [False] * (sum1 + 1)
        dp[0] = True
        for i in nums:
            for j in range(sum1, i - 1, -1):
                dp[j] = dp[j - i] or dp[j]
        return dp[sum1]
