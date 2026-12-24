class TimeMap:
    # at or before timestamp, so we need to round down
    # if we return and the timestamp at l is greater than timestmap,
    # we need to return "" because that means this is earlier
    # than all existing values
    
    def binarysearch(self, arr, target):
        l = 0
        r = len(arr)-1
        ind = -1
        while l <= r:
            m = (l+r)//2

            if arr[m][0] == target:
                return m
            elif arr[m][0] < target:
                ind = m
                l = m+1
            else:
                r = m-1
        return ind
    def __init__(self):
        self.map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.map:
            self.map[key] = []
        
        ind = self.binarysearch(self.map[key], timestamp)
        self.map[key].insert(ind+1, (timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.map:
            return ""
        
        ind = self.binarysearch(self.map[key], timestamp)
        if ind == -1:
            return ""
        if self.map[key][ind][0] > timestamp:
            return ""
        else:
            return self.map[key][ind][1]
