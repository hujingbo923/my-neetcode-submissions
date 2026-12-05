class Solution:
    def findCheapestPrice(
        self, n: int, flights: List[List[int]], src: int, dst: int, k: int
    ) -> int:
        d = [float("inf")] * (n + 1)
        d[src] = 0
        for _ in range(k + 1):
            temp = d[:]
            for i, j, h in flights:
                if d[i] != float("inf") and d[i] + h < temp[j]:
                    temp[j] = d[i] + h
            d = temp
        return d[dst] if d[dst] != float("inf") else -1
