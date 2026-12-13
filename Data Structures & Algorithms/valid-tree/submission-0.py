class DSU:
    def __init__(self, n: int):
        self.cap = [1] * n
        self.count = n
        self.parent = [i for i in range(n)]

    def find(self, node: int):
        if self.parent[node] == node:
            return node
        else:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

    def union(self, node1: int, node2: int):
        p1 = self.find(node1)
        p2 = self.find(node2)
        if p1 == p2:
            return False
        if self.cap[p1] < self.cap[p2]:
            self.cap[p2] += self.cap[p1]
            self.parent[p1] = p2
        else:
            self.cap[p1] += self.cap[p2]
            self.parent[p2] = p1
        self.count -= 1
        return True


class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        dsu = DSU(n)
        for i, j in edges:
            dsu.union(i, j)
        if dsu.count != 1:
            return False
        return True
