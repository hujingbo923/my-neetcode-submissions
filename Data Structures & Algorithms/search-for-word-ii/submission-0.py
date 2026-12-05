class node:
    def __init__(self):
        self.children = {}
        self.end = False


class PrefixTree:
    def __init__(self):
        self.root = node()

    def insert(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = node()
            cur = cur.children[c]
        cur.end = True

    def search(self, word: str) -> bool:
        cur = self.root
        for c in word:
            if c not in cur.children:
                return False
            cur = cur.children[c]
        if cur.end == True:
            return True
        else:
            return False

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for c in prefix:
            if c not in cur.children:
                return False
            cur = cur.children[c]
        return True


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        pre = PrefixTree()
        for i in words:
            pre.insert(i)

        def dfs(i, j, path):
            nonlocal ans
            if i < 0 or i >= m or j < 0 or j >= n or board[i][j] == "#":
                return
            path += board[i][j]
            ch = board[i][j]
            if pre.startsWith(path) == False:
                return
            if pre.search(path) == True:
                ans.add("".join(path))
            board[i][j] = "#"
            dfs(i + 1, j, path)
            dfs(i - 1, j, path)
            dfs(i, j + 1, path)
            dfs(i, j - 1, path)
            board[i][j] = ch
            return

        m = len(board)
        n = len(board[0])
        ans = set()
        for i in range(m):
            for j in range(n):
                dfs(i, j, "")
        return list(ans)
