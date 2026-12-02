class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        hashmap = set(wordList)
        if endWord not in hashmap or beginWord == endWord:
            return 0
        q = deque()
        q.append([beginWord, 1])
        visited = set()
        visited.add(beginWord)
        while q:
            temp = q.popleft()
            for i in range(len(temp[0])):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    temp1 = temp[0][:i] + ch + temp[0][i + 1 :]
                    if temp1 == endWord:
                        return temp[1] + 1
                    if temp1 in hashmap and temp1 not in visited:
                        visited.add(temp1)
                        q.append([temp1, temp[1] + 1])
        return 0
