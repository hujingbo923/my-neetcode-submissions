class DSU:
    def __init__(self, n: int):
        self.parent = [i for i in range(n)]
        self.cap = [1] * n
        self.num = n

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
            self.cap[p2] += self.cap[p1]
            self.parent[p1] = p2
            self.num -= 1
        else:
            self.cap[p1] += self.cap[p2]
            self.parent[p2] = p1
            self.num -= 1


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        dsu = DSU(n)
        m = len(edges)
        for i, j in edges:
            dsu.union(i, j)
        return dsu.num
