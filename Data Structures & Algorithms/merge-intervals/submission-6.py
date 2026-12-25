class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x:x[0])
        # end value is always greater than the start value but not necessarily less than the start value of the next, so we should check if, if that is the case we merge
        if len(intervals) == 0:
            return []
        curIndex = 0
        curInterval = []
        res = []

        while curIndex < len(intervals):
            curInterval = intervals[curIndex]
            # see if we can merge with anyone from curIndex + 1
            for i in range(curIndex + 1, len(intervals)):
                next = intervals[i]
                # check for merge availability
                if next[0] <= curInterval[1]:
                    curInterval[1] = max(curInterval[1], next[1])
                    curIndex += 1
                else:
                    break # no merge available
            # add it to the res
            res.append(curInterval.copy())
            curIndex += 1
        return res
        