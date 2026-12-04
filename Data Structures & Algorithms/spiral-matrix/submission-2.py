class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        # graph problem
        seen = set()

        # chosen direction go full straight into that before finding a new direction
        dirs = [[0,1], [1,0],[0,-1],[-1,0]]
        res = []

        def isValid(i,j):
            return not ((i >= len(matrix ) or i < 0) or (j >= len(matrix[0]) or (j < 0)))
        
        def dfs(i,j, lastDir):
            if (i,j) in seen:
                return
            seen.add((i,j))
            # print(f"last direction was {lastDir} we have {res}")
            res.append(matrix[i][j])
            newI,newJ = i + lastDir[0], j + lastDir[1]
            if (newI,newJ) not in seen and isValid(newI,newJ):
                dfs(newI,newJ, lastDir)
                return
            else:
                # this direction doesn't suffice anymore. check for next priority
                for dir in dirs:
                    newI,newJ = i + dir[0], j + dir[1]
                    if (newI,newJ) not in seen and isValid(newI,newJ):
                        dfs(newI,newJ, dir.copy())
                        break
            return
        
        dfs(0,0,[0,1])
        return res