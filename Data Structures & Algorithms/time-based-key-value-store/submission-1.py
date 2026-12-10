class TimeMap:

    def __init__(self):
        self.timemap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.timemap:
            self.timemap[key] = []
        self.timemap[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        timestamps = self.timemap.get(key, [])
        l = 0
        r = len(timestamps)-1
        res = ""
        while l <= r:
            m = l + (r-l) // 2
            if timestamps[m][1] <= timestamp:
                res = timestamps[m][0]
                l = m + 1
            else:
                r = m - 1
        return res
