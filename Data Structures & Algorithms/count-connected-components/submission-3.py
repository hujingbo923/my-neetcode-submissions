class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = [False] * n
        hashmap = defaultdict(list)
        for i in range(len(edges)):
            hashmap[edges[i][1]].append(edges[i][0])
            hashmap[edges[i][0]].append(edges[i][1])

        def bfs(i):
            q = deque()
            q.append(i)
            visited[i] = True
            while q:
                temp = q.popleft()
                for j in hashmap[temp]:
                    if visited[j] == False:
                        visited[j] = True
                        q.append(j)
            return

        cnt = 0
        for i in range(n):
            if visited[i] == False:
                bfs(i)
                cnt += 1
        return cnt
