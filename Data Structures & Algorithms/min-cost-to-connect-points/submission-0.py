class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        visited = set()
        n = len(points)
        heap = [(0, 0)]
        ans = 0
        while heap:
            cost, i = heapq.heappop(heap)
            if i in visited:
                continue
            visited.add(i)
            ans += cost
            x1, y1 = points[i]
            for j in range(n):
                if j not in visited:
                    x2, y2 = points[j]
                    cost1 = abs(x1 - x2) + abs(y1 - y2)
                    heapq.heappush(heap, (cost1, j))
        return ans
