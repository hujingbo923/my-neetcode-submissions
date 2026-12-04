class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        ans = 0
        m, n = len(matrix), len(matrix[0])
        dp = [[0 for _ in range(n)] for _ in range(m)]
        dire = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        def dfs(i, j):
            if dp[i][j] != 0:
                return dp[i][j]
            length = 1  # 只包含自己就算1
            for di, dj in dire:
                i1 = i + di
                j1 = j + dj
                if 0 <= i1 < m and 0 <= j1 < n and matrix[i1][j1] > matrix[i][j]:
                    length = max(length, dfs(i1, j1) + 1)
            dp[i][j] = length
            return length

        for i in range(m):
            for j in range(n):
                ans = max(ans, dfs(i, j))
        return ans
