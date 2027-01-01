class TimeMap:

    def __init__(self):
        self.tm = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.tm[key].append([timestamp, value])
        

    def get(self, key: str, timestamp: int) -> str:
        l, r = 0, len(self.tm[key])
        while l < r:
            mid = (l + r) // 2
            if timestamp < self.tm[key][mid][0]:
                r = mid 
            else:
                l = mid + 1
        # print(self.tm[key], l, self.tm[key][l][0], timestamp)
        # if self.tm[key][l][0] == timestamp:
        #     return self.tm[key][l][1] 
        
        return self.tm[key][l - 1][1] if l > 0 else ''
