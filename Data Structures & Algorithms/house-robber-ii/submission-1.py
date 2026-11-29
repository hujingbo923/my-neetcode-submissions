class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        ans = [0] * n
        ans1 = 0
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])
        ans[0] = nums[0]
        ans[1] = max(nums[0], nums[1])
        for i in range(2, n - 1):
            ans[i] = max(ans[i - 1], ans[i - 2] + nums[i])
        ans1 = ans[n - 2]
        ans = [0] * n
        ans[1] = nums[1]
        ans[2] = max(nums[1], nums[2])
        for i in range(3, n):
            ans[i] = max(ans[i - 1], ans[i - 2] + nums[i])
        ans1 = max(ans1, ans[n - 1])
        return ans1
