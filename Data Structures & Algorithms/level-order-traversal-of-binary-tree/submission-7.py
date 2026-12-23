# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        out = []
        q = deque()
        q.append(root)

        while q:
            qlen = len(q)
            level = []
            hasvalid = False
            for i in range(qlen):
                curr = q.popleft()
                if curr:
                    hasvalid = True
                    q.append(curr.left)
                    q.append(curr.right)
                    level.append(curr.val)

                
            
            if not hasvalid:
                break

            out.append(level)
        return out

                