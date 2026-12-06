class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        hashmap = defaultdict(list)
        indegree = {c: 0 for w in words for c in w}  # 可以避免转字符转数字
        n = len(words)
        for i in range(n - 1):
            j = 0
            lenmin = min(len(words[i]), len(words[i + 1]))
            if words[i][:lenmin] == words[i + 1][:lenmin] and len(words[i]) > len(words[i + 1]):
                return ""
            if words[i][:lenmin] == words[i + 1][:lenmin] and len(words[i]) <= len(words[i + 1]):
                continue
            while j < lenmin and words[i][j] == words[i + 1][j]:
                j += 1
            hashmap[words[i][j]].append(words[i + 1][j])
            indegree[words[i + 1][j]] += 1
        q = deque()
        for i in indegree:
            if indegree[i] == 0:
                q.append(i)
        ans = []
        while q:
            temp = q.popleft()
            ans.append(temp)
            for i in hashmap[temp]:
                indegree[i] -= 1
                if indegree[i] == 0:
                    q.append(i)
        return "".join(ans) if len(indegree) == len(ans) else ""
