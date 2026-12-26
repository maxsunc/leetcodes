# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        
        res = root
        resDepth = 0
        def dfsHasPQ(curNode, depth):
            nonlocal resDepth
            nonlocal res
            # returns [hasP, hasQ]

            if not curNode:
                return [False, False]
            left = dfsHasPQ(curNode.left, depth + 1)
            right = dfsHasPQ(curNode.right, depth + 1)
            output = [False,False]
            if p.val == curNode.val or left[0] or right[0]:
                output[0] = True
            if q.val == curNode.val or left[1] or right[1]:
                output[1] = True

            # if the output is [True,True] we can use this
             
            if output[0] == True and output[1] == True and depth > resDepth:
                res = curNode
                resDepth = depth
            return output
        dfsHasPQ(root, 0)
        return res