class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        nums3 = []
        i, j = 0, 0
        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                nums3.append(nums1[i])
                i += 1
            elif nums2[j] <= nums1[i]:
                nums3.append(nums2[j])
                j += 1
        if i == len(nums1):
            while j < len(nums2):
                nums3.append(nums2[j])
                j += 1
        if j == len(nums2):
            while i < len(nums1):
                nums3.append(nums1[i])
                i += 1
        n = len(nums3)
        if n % 2 != 0:
            return float(nums3[n // 2])
        else:
            return (float(nums3[n // 2]) + float(nums3[n // 2 - 1])) / 2
