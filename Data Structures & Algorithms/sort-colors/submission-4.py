class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        colors = [0,0,0]
        for num in nums:
            colors[num] += 1
        # print(colors)
        res = []
        ptr = 0
        for i,quantity in enumerate(colors):
            for j in range(0, quantity):
                nums[ptr] = i
                ptr += 1