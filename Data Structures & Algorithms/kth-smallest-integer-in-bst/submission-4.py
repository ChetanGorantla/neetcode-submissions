# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # at each step, get # of elements smaller than itself
        # in children
        # if that # equals k-1, we found our solution
        # if it's greater than k-1, shift to left child
        # if its less than k-1, shift to right child
        # when shifting modify the # of elements we need to match
        # so that should be a parameter

        # when we check # of elements less than curr, we check left side
        # if found < tgt, shift to curr.right
        # and update tgt to be tgt-found-1
        # if found > tgt, shift to curr.left
        # and maintain tgt
        # if found == tgt, return this val

        # define two dfs functions

        # also, if we do inorder traversal
        # and track what value we're at
        # and return when we're at that value
        # that works too
        # and probably simpler

        # we have to do it recursively

        val = None
        step = k-1
        def dfs(curr):
            nonlocal val
            nonlocal step
            if not curr:
                return
            
            if val != None:
                return
            
            if step < 0:
                return
            
            # this node exists and we haven't found a valid sol yet
            
            dfs(curr.left)
            if val != None:
                return
            if step == 0:
                val = curr.val
                return
            #print(step, curr.val)
            step-=1
            dfs(curr.right)

            

            return
        
        dfs(root)
        return val