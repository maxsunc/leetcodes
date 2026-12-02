class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        # if you can form a sum of sum(nums) // 2
        if sum(nums) % 2 != 0:
            return False


        sumTarget = sum(nums) // 2
        memo = {}
        def dfs(curSum, i):
            # each item is either take or no take
            if curSum == sumTarget:
                return True
            if curSum > sumTarget or i >= len(nums):
                memo[(curSum,i)] = True
                return False
            
            if (curSum,i) in memo:
                return memo[(curSum,i)]
            val = dfs(curSum, i + 1) or dfs(curSum + nums[i], i + 1)
            memo[(curSum, i)] = val
            return val
        return dfs(0,0)