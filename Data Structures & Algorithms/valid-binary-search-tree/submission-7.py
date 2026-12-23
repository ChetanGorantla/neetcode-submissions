# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # define a low and high bound for this node
        # at each step, check to see if curr node falls in the range
        # if not, return false
        # if so, we need to check if children fall in new range
        # for left child, low is same, high is min(curr.val, high)
        # for right child, high is same, low is max(curr.val, low)
        
        def dfs(curr, low, high):
            if not curr:
                return True
            
            # this value exists, compare it
            if not (curr.val > low and curr.val < high):
                return False
            
            # this meets range. see if children meet range
            return dfs(curr.left, low, min(curr.val, high)) and dfs(curr.right, max(curr.val, low), high)
        
        return dfs(root, -sys.maxsize, sys.maxsize)