class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        heap = [-i for i in count.values()]
        heapq.heapify(heap)
        q = deque()
        time = 0
        while heap or q:
            time += 1
            if heap:
                temp = heapq.heappop(heap)
                temp += 1
                if temp != 0:
                    q.append((temp, time + n))
            if q and q[0][1] == time:
                temp1 = q.popleft()
                heapq.heappush(heap, temp1[0])
        return time
