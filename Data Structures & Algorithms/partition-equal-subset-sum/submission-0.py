class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        sum1 = 0
        for i in range(len(nums)):
            sum1 += nums[i]
        if sum1 % 2 != 0:
            return False
        n = len(nums)
        dp = [[False for _ in range(sum1 // 2 + 1)] for _ in range(n + 1)]
        dp[0][0] = True
        for i in range(1, n + 1):
            for j in range(sum1 // 2 + 1):
                if j - nums[i - 1] >= 0:
                    dp[i][j] = dp[i - 1][j] or dp[i - 1][j - nums[i - 1]]
                else:
                    dp[i][j] = dp[i - 1][j]
        return dp[n][sum1 // 2]
