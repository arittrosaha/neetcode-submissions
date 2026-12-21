# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def dfs(root: Option[TreeNode]) -> int:
            if not root:
                return 0
            
            leftMaxDepth = dfs(root.left)
            rightMaxDepth = dfs(root.right)

            return max(leftMaxDepth, rightMaxDepth) + 1
        return dfs(root)