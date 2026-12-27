class TimeMap:

    def __init__(self):
        # store by key a
        self.map = defaultdict(list) # store: key : (timestamp, value)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.map[key].append((timestamp, value))



    def get(self, key: str, timestamp: int) -> str:
        # return "" if no matches (aka, the first element is greater than timestamp or theres nothing)
        if len(self.map[key]) == 0:
            return ""
        # otherwise return the greater prev timestamp: prev <= timestamp
        # here there is potentially a match

        arr = self.map[key]
        bestInd = -1
        # do binary search on this john
        l,r = 0, len(arr) - 1
        while r >= l:
            mid = l + (r - l ) // 2

            if arr[mid][0] <= timestamp:
                bestInd = mid
                l = mid + 1
            else:
                r = mid - 1
        return arr[bestInd][1] if bestInd != -1 else ""

# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)