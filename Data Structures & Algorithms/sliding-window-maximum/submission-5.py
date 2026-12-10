class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        n = len(nums)
        ans = []
        for i in range(n):
            while q and nums[q[-1]] <= nums[i]:
                q.pop()
            q.append(i)
            while q and q[0] < i - k + 1:
                q.popleft()
            if i >= k - 1:
                ans.append(nums[q[0]])
        return ans
