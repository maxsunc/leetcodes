class ParkingSystem:

    def __init__(self, big: int, medium: int, small: int):
        self.spaces = [small,medium,big]
        self.sizeToIndex = {1 : 2, 2 : 1, 3 : 0}

    def addCar(self, carType: int) -> bool:
        index = self.sizeToIndex[carType]

        # for i in range(index, 3):
        if self.spaces[index] > 0:
            self.spaces[index] -= 1
            return True

        return False
        


# Your ParkingSystem object will be instantiated and called as such:
# obj = ParkingSystem(big, medium, small)
# param_1 = obj.addCar(carType)