class Solution:
    def trap(self, height: list[int]) -> int:
        leftMax,rightMax = 0,0

        res = 0
        l,r = 0, len(height) - 1
        while r >= l:
            if leftMax <= rightMax:
                # right is the smallest it will ever be
                res += max((min(leftMax,rightMax) - height[l]), 0)
                leftMax = max(height[l], leftMax)
                l += 1
            else:
                res += max((min(leftMax,rightMax) - height[r]), 0)
                rightMax = max(height[r],rightMax)
                r -= 1
        
        return res
