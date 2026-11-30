class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        prefix = [0] * len(nums)
        prefix[0] = nums[0]
        for i in range(1, len(nums)):
            prefix[i] = prefix[i - 1] + nums[i]
        ans = nums[0]
        min_prefix = 0
        for current in prefix:
            ans = max(ans, current - min_prefix)
            min_prefix = min(min_prefix, current)
        return ans
