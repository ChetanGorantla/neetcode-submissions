# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # maintain the max value seen along this path
        # if this value is greater than that max value, 
        # this is a good node
        # at each step return a count

        # initial max value is -sys.maxsize

        def dfs(curr, maxval):
            if not curr:
                return 0
            
            # this value exists, compare it to maxval
            total = 0
            if curr.val >= maxval:
                total += 1
                maxval = curr.val

            total += dfs(curr.left, maxval) + dfs(curr.right, maxval)
            return total
        
        return dfs(root, -sys.maxsize)