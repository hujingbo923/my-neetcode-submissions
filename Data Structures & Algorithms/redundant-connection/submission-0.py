class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        hashmap = defaultdict(list)
        income = [0] * (n + 1)
        for i, j in edges:
            hashmap[i].append(j)
            hashmap[j].append(i)
            income[i] += 1
            income[j] += 1

        q = deque()
        for i in range(1, n + 1):
            if income[i] == 1:
                q.append(i)

        while q:
            i = q.popleft()
            income[i] -= 1
            for j in hashmap[i]:
                income[j] -= 1
                if income[j] == 1:
                    q.append(j)

        for i, j in reversed(edges):
            if income[i] == 2 and income[j]:  # 这里如果income都大于2，那么删掉这个并不会把环打开
                return [i, j]
        return []
