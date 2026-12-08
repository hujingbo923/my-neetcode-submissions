class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        big = max(nums[0:k])
        ans = []
        ans.append(big)
        l = 1
        for i in range(k + 1, len(nums) + 1):
            if nums[l - 1] == big:
                big = max(nums[l:i])
            if nums[i - 1] > big:
                big = nums[i - 1]
            l += 1
            ans.append(big)
        return ans
        # 会tle
