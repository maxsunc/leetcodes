class FrontMiddleBackQueue:

    def __init__(self):
        self.arr = []

    def pushFront(self, val: int) -> None:
        self.arr.insert(0,val)
        

    def pushMiddle(self, val: int) -> None:
        middle = len(self.arr) // 2
        self.arr.insert(middle, val)        

    def pushBack(self, val: int) -> None:
        self.arr.append(val)
        

    def popFront(self) -> int:
        if not self.arr:
            return -1
        return self.arr.pop(0)
        

    def popMiddle(self) -> int:
        if not self.arr:
            return -1
        middle = (len(self.arr) - 1) // 2
        val = self.arr[middle]
        self.arr.pop(middle)
        return val
        

    def popBack(self) -> int:
        if not self.arr:
            return -1
        return self.arr.pop(len(self.arr) - 1)
        


# Your FrontMiddleBackQueue object will be instantiated and called as such:
# obj = FrontMiddleBackQueue()
# obj.pushFront(val)
# obj.pushMiddle(val)
# obj.pushBack(val)
# param_4 = obj.popFront()
# param_5 = obj.popMiddle()
# param_6 = obj.popBack()