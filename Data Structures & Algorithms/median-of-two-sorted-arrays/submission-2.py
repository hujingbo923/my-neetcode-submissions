class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        if len(A) > len(B):
            A, B = B, A
        m, n = len(A), len(B)
        l = 0
        r = m
        half = (m + n + 1) // 2
        while l <= r:
            i = (l + r) // 2
            j = half - i
            l1 = A[i - 1] if i > 0 else float("-inf")
            r1 = A[i] if i < m else float("inf")
            l2 = B[j - 1] if j > 0 else float("-inf")
            r2 = B[j] if j < n else float("inf")
            if l1 <= r2 and l2 <= r1:
                if (m + n + 1) % 2 == 0:
                    return max(float(l1), float(l2))
                else:
                    return (max(l1, l2) + min(r1, r2)) / 2
            if l1 <= r2:
                l = i + 1
            if l1 > r2:
                r = i - 1
