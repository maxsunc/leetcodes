class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        
        # either take or dont take
        # backtracking
        candidates.sort()
        res = []

        path = []
        def dfs(start, leftOver):
            if leftOver == 0:
                res.append(path.copy())
                return
            # explore all possible paths
            for i in range( start, len(candidates)):
                c = candidates[i]
                if leftOver < c:
                    break
                
                # here we can take it
                path.append(c)
                dfs(i, leftOver - c)
                path.pop()

        dfs(0, target)
        return res