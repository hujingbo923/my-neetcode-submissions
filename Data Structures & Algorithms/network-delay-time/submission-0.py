class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        time = defaultdict(list)
        for i in range(len(times)):
            time[times[i][0]].append([times[i][1], times[i][2]])
        dist = [float("inf")] * (n + 1)
        dist[k] = 0
        heap = [(0, k)]
        while heap:
            d, now = heapq.heappop(heap)
            if d > dist[now]:
                continue
            for v, w in time[now]:
                if d + w < dist[v]:
                    dist[v] = d + w
                    heapq.heappush(heap, (dist[v], v))
        if max(dist[1:]) == float("inf"):
            return -1
        else:
            return max(dist[1:])
