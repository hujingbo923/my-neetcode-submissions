class node:
    def __init__(self):
        self.search = {}
        self.end = None


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = node()
        for i in words:
            cur = root
            for j in i:
                if j not in cur.search:  # 要从头存，找不到这个字符就新建
                    cur.search[j] = node()
                cur = cur.search[j]  # 选择j对应的那条路
            cur.end = i

        dire = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        m, n = len(board), len(board[0])

        def dfs(i, j, parent):
            # nonlocal ans 不重新赋值的话就不用写
            if board[i][j] not in parent.search:
                return
            ch = board[i][j]
            cur = parent.search[ch]  # 必须找下一个字符，在找parent无意义了
            board[i][j] = "#"
            if cur.end != None:
                ans.append(cur.end)
                cur.end = None
            for di, dj in dire:
                i1 = i + di
                j1 = j + dj
                if 0 <= i1 < m and 0 <= j1 < n and board[i1][j1] != "#":
                    dfs(i1, j1, cur)
            board[i][j] = ch
            if not cur.search:
                del parent.search[ch]
            return

        ans = []
        for i in range(m):
            for j in range(n):
                dfs(i, j, root)
        return ans
