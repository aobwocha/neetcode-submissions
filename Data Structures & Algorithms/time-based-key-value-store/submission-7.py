class TimeMap:

    def __init__(self):
        self.store = collections.defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        vals = self.store[key]
        l, r = 0, len(vals) - 1
        res = ""

        while l <= r:
            m = (r + l) // 2
            if vals[m][1] == timestamp:
                res = vals[m][0]
                return res
            
            if vals[m][1] > timestamp:
                r = m - 1
            else:
                res = vals[m][0]
                l = m + 1
        
        return res
