class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # return the minimium window substring, every character int is inside the windowm, if there is none return ""

        if len(t) > len(s):
            return ""

        # dynamic sliding window until we have the occurances then reduce until we dont


        # ADOBECODEBANC
        
        tOcc = {}
        sOcc = {}
        resLength = math.inf
        res = (0,0)
        for c in t:
            tOcc[c] = tOcc.get(c,0) + 1
        
        def tInSubstring() -> bool:
            for c in tOcc:
                if sOcc.get(c, 0) < tOcc.get(c,0):
                    return False
            return True
        
        l = 0
        for r in range(0, len(s)):
            sOcc[s[r]] = sOcc.get(s[r], 0) + 1

            while tInSubstring():
                # compare with res
                if resLength > r - l + 1:
                    res = (l, r)
                    resLength = r - l + 1
                # remove it
                sOcc[s[l]] -= 1
                l += 1
        
        return s[res[0]:res[1] + 1] if resLength != math.inf else ""