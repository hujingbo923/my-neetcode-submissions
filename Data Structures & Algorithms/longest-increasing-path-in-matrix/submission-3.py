class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        m = len(matrix)
        n = len(matrix[0])
        rudu = [[0 for _ in range(n)] for _ in range(m)]
        hashmap = defaultdict(list)
        dire = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        for i in range(m):
            for j in range(n):
                for di, dj in dire:
                    i1, j1 = i + di, j + dj
                    if 0 <= i1 < m and 0 <= j1 < n and matrix[i1][j1] < matrix[i][j]:
                        hashmap[(i, j)].append((i1, j1))
                        rudu[i1][j1] += 1
        q = deque()
        cnt = 0
        for i in range(m):
            for j in range(n):
                if rudu[i][j] == 0:
                    q.append((i, j))
        while q:
            length = len(q)
            cnt += 1
            for _ in range(length):
                temp = q.popleft()
                for x, y in hashmap[temp]:
                    rudu[x][y] -= 1
                    if rudu[x][y] == 0:
                        q.append((x, y))
        return cnt
