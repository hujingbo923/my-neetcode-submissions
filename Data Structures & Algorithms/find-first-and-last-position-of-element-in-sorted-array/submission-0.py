class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        l, r = 0, len(nums) - 1
        ans = []
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == target:
                l1 = mid
                r1 = mid
                while l1 >= 0 and nums[l1] == target:
                    l1 -= 1
                while r1 < len(nums) and nums[r1] == target:
                    r1 += 1
                ans.append(l1 + 1)
                ans.append(r1 - 1)
                break
            if nums[mid] < target:
                l = mid + 1
            if nums[mid] > target:
                r = mid - 1
        if not ans:
            return [-1, -1]
        return ans
