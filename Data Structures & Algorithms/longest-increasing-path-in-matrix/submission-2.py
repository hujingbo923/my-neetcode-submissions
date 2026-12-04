class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        ans = 0
        m, n = len(matrix), len(matrix[0])
        dp = [[0 for _ in range(n)] for _ in range(m)]

        def dfs(i, j, now):
            if i < 0 or i >= m or j < 0 or j >= n or matrix[i][j] <= now:
                return 0
            if dp[i][j] != 0:
                return dp[i][j]

            temp = max(
                dfs(i + 1, j, matrix[i][j]) + 1,
                dfs(i - 1, j, matrix[i][j]) + 1,
                dfs(i, j + 1, matrix[i][j]) + 1,
                dfs(i, j - 1, matrix[i][j]) + 1,
            )
            dp[i][j] = temp
            return dp[i][j]

        for i in range(m):
            for j in range(n):
                ans = max(ans, dfs(i, j, float("-inf")))
        return ans
