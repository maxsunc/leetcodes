class OrderedStream:

    def __init__(self, n: int):
        self.arr = [""] * n
        self.ptr = 0

    def insert(self, idKey: int, value: str) -> list[str]:
        index = idKey - 1
        self.arr[index] = value
        res = []
        while self.ptr < len(self.arr) and self.arr[self.ptr] != "":
            res.append(self.arr[self.ptr])
            self.ptr += 1
        return res

        


# Your OrderedStream object will be instantiated and called as such:
# obj = OrderedStream(n)
# param_1 = obj.insert(idKey,value)