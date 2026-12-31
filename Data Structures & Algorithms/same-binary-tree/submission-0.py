# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def preOrder(root: Optional[TreeNode]) -> List[int|None]:
            if not root:
                return [None]
            
            left = preOrder(root.left)
            right = preOrder(root.right)

            return [root.val] + left + right
        
        return preOrder(p) == preOrder(q)