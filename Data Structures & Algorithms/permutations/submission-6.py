class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        # backtracking

        # distinct ints btw
        taken = set()
        res = []
        def backtrack(path):
            if len(taken) == len(nums):
                res.append(path.copy())
                return
            
            for i in range(0, len(nums)):
                val = nums[i]
                if val not in taken:
                    taken.add(val)
                    path.append(val)
                    backtrack(path)
                    taken.discard(val)
                    path.pop()

        backtrack([])
        return res
