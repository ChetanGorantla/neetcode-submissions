# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # 1 2 4 5 3 6 7
        # 4 2 5 1 6 3 7
        #     1
        #.  2.  3
        #. 4 5 6 7

        # for each value in preorder, jump into inorder
        # in a recursive call, define a boundary of indices

        ind = {}
        for i in range(len(inorder)):
            ind[inorder[i]] = i
        i = 0
        def dfs(l, r):
            nonlocal i

            if l > r:
                return None


            val = preorder[i]
            curr = TreeNode(val)
            i+=1

            curr.left = dfs(l, ind[val]-1)
            curr.right = dfs(ind[val]+1, r)

            return curr
        
        return dfs(0, len(preorder)-1)
