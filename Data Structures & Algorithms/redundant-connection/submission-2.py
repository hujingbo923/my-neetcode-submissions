class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.cap = [1] * (n)
        self.qu = n

    def find(self, node):
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, node1, node2):
        p1 = self.find(node1)
        p2 = self.find(node2)
        if p1 == p2:
            return False
        if self.cap[p1] < self.cap[p2]:
            self.parent[p1] = p2
            self.cap[p2] += self.cap[p1]
        else:
            self.parent[p2] = p1
            self.cap[p1] += self.cap[p2]
        return True


class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        dsu = DSU(n + 1)
        for edge in edges:
            if dsu.find(edge[0]) == dsu.find(edge[1]):
                return [edge[0], edge[1]]
            dsu.union(edge[0], edge[1])
        return []
