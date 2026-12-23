# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # just keep traversing down single paths
        # if we ever need to split paths, that's our answer
        # if we ever find p or q, that's our answer
        located = None
        def dfs(curr):
            nonlocal located

            if not curr:
                return

            if located:
                return
            
            # curr value exists
            if curr == p or curr == q:
                located = curr
                return
            
            # need to split paths
            if (p.val < curr.val and q.val > curr.val) or (q.val < curr.val and p.val > curr.val):
                located = curr
                return
            elif p.val < curr.val:
                dfs(curr.left)
            else:
                dfs(curr.right)
            
        
        dfs(root)
        return located


            