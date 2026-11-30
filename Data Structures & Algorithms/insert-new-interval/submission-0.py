class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        output = []
        n = len(intervals)
        l, r = newInterval[0], newInterval[1]
        i = 0
        while i < n and intervals[i][1] < l:
            output.append(intervals[i])
            i += 1
        while i < n and intervals[i][1] >= l and intervals[i][0] <= r:
            l = min(intervals[i][0], l)
            r = max(intervals[i][1], r)
            i += 1
        output.append([l, r])
        while i < n:
            output.append(intervals[i])
            i += 1
        return output
