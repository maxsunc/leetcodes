class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        

        # 
        memo = {}
        # track curWord, and index. if curWord matches something take it, or dont take it (fork in the 
        def backtrack(curWord, i):
            if i == len(s):
                return len(curWord) == 0
            curWord += s[i]
            if ((curWord,i) in memo):
                return memo[(curWord,i)]
            if curWord in wordDict and backtrack("", i + 1):
                return True
            
            val = backtrack(curWord, i + 1)
            memo[(curWord,i)] = val
            return val
        

        return backtrack("", 0)
                