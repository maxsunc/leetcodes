class MedianFinder:

    def __init__(self):
        # max heap for first half
        # min heap for the 2nd half
        # track legnth
        self.maxHeap = []
        self.minHeap = []
        self.length = 0

        

    def addNum(self, num: int) -> None:
        # add to the left Heap
        heapq.heappush(self.maxHeap, -num)
        self.length += 1
        # push max heap's max value over
        val = -heapq.heappop(self.maxHeap)
        heapq.heappush(self.minHeap, val)
        # length of 2nd half exceeds 2 in difference of first half
        if len(self.minHeap) > len(self.maxHeap) + 1:
            ele = heapq.heappop(self.minHeap)
            heapq.heappush(self.maxHeap, -ele)

    def findMedian(self) -> float:
        # if the length is even take top of both and average them
        
        # if length is odd, take max heap element top
        if self.length % 2 == 1:
            return self.minHeap[0]
        return (self.minHeap[0] - self.maxHeap[0]) / 2

# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()