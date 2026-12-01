class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        

        # 
        memo = {}
        # assume at a new index at i from here can we produce a 
        def dp(i):
            if i == len(s):
                return True
            if (i in memo):
                return memo[i]
            curWord = ""
            for j in range(i, len(s)):
                curWord += s[j]
                if curWord in wordDict and dp(j + 1):
                    return True
            memo[i] = False
            return False

        return dp( 0)
                