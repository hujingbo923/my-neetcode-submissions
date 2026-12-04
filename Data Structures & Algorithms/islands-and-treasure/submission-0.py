class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        dir = [[-1, 0], [1, 0], [0, 1], [0, -1]]

        def bfs():
            now = 0
            while q:
                length = len(q)
                now += 1
                for _ in range(length):
                    hang, lie = q.popleft()
                    for i, j in dir:
                        hang1 = hang + i
                        lie1 = lie + j
                        if 0 <= hang1 < m and 0 <= lie1 < n and grid[hang1][lie1] == 2147483647:
                            q.append((hang1, lie1))
                            grid[hang1][lie1] = now
            return

        m = len(grid)
        n = len(grid[0])
        q = deque()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    q.append((i, j))
        bfs()
