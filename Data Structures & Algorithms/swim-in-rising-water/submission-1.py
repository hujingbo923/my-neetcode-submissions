class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        visited = set()
        visited.add((0, 0))
        heap = [(grid[0][0], 0, 0)]
        while heap:
            t, b, c = heapq.heappop(heap)
            if b == n - 1 and c == n - 1:
                return t
            for dl, dr in ((-1, 0), (1, 0), (0, 1), (0, -1)):
                if 0 <= b + dl < n and 0 <= c + dr < n and (b + dl, c + dr) not in visited:
                    visited.add((b + dl, c + dr))
                    heapq.heappush(heap, (max(t, grid[b + dl][c + dr]), b + dl, c + dr))
