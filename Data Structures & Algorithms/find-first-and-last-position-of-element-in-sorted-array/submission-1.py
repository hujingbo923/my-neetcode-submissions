class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        l = self.search(nums, target, 1)
        r = self.search(nums, target, 0)
        return [l, r]

    def search(self, nums, target, flag):
        l, r = 0, len(nums) - 1
        ans = -1
        while l <= r:
            m = (l + r) // 2
            if nums[m] == target:
                ans = m
                if flag:
                    r = m - 1
                else:
                    l = m + 1
            if nums[m] > target:
                r = m - 1
            if nums[m] < target:
                l = m + 1
        return ans
