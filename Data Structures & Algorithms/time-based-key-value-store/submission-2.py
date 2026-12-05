class TimeMap:

    def __init__(self):
        self.keyToValues = defaultdict(list) 
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.keyToValues[key].append((value, timestamp))
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.keyToValues or not self.keyToValues[key]:
            return ""
            
        values = self.keyToValues[key] 
        l = 0
        r = len(values) - 1
        timestamp_prev_idx = -1 

        while l <= r:
            m = l + ((r - l) // 2)
            val, ts = values[m] 
            if ts == timestamp:
                return val
            elif ts < timestamp:
                timestamp_prev_idx = max(timestamp_prev_idx, m)
                l = m + 1
            else:
                r = m - 1

        if timestamp_prev_idx == -1:
            return "" 

        return values[timestamp_prev_idx][0]