class TimeMap:
    def __init__(self):
        self.keyst = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.keyst[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.keyst:
            return ""
        arr = self.keyst[key]
        l, r = 0, len(arr) - 1
        ans = ""
        while l <= r:
            mid = (l + r) // 2
            if arr[mid][0] <= timestamp:
                ans = arr[mid][1]
                l = mid + 1
            if arr[mid][0] > timestamp:
                r = mid - 1
        return ans
