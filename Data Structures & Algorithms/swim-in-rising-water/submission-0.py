class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)

        def reach(time):
            visited = set()

            def dfs(hang, lie):
                if (
                    (hang, lie) not in visited
                    and 0 <= hang < n
                    and 0 <= lie < n
                    and grid[hang][lie] <= time
                ):
                    if hang == n - 1 and lie == n - 1:
                        return True
                    visited.add((hang, lie))
                    if (
                        dfs(hang + 1, lie)
                        or dfs(hang - 1, lie)
                        or dfs(hang, lie + 1)
                        or dfs(hang, lie - 1)
                    ):
                        return True
                return False

            return dfs(0, 0)

        l = 0
        r = n * n - 1
        while l < r:
            mid = (l + r) // 2
            if reach(mid):
                r = mid
            else:
                l = mid + 1
        return l
