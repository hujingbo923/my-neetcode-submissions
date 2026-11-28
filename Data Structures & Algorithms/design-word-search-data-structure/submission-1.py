class node:
    def __init__(self):
        self.search = {}
        self.end = False


class WordDictionary:
    def __init__(self):
        self.root = node()

    def addWord(self, word: str) -> None:
        cur = self.root
        for i in word:
            if i not in cur.search:
                cur.search[i] = node()
            cur = cur.search[i]
        cur.end = True

    def search(self, word: str) -> bool:
        cur = self.root

        def dfs(index, word):
            for pos, i in enumerate(word):
                if i == ".":
                    for j in index.search.values():
                        if dfs(j, word[pos + 1 :]):
                            return True
                    return False
                if i not in index.search:
                    return False
                index = index.search[i]
            if index.end == True:
                return True
            return False

        return dfs(cur, word)
