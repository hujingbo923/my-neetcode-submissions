class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        hashmap = defaultdict(list)

        def dfs(i, j):
            if i == j:
                return True
            visited[i] = True
            for k in hashmap[i]:
                if visited[k] == False:
                    if dfs(k, j):
                        return True
            return False

        for i, j in edges:
            visited = [False] * (n + 1)
            if dfs(i, j):
                return [i, j]
            hashmap[i].append(j)
            hashmap[j].append(i)  # 先查是否连通再加，如果这时候连通了，再加上必成环
        return []
