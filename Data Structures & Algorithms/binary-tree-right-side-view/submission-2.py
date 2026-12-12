from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
            
        queue = deque([root])
        right_most = [root.val]
        while len(queue):
            for i in range(len(queue)):
                current_node = queue.popleft()
                if current_node and current_node.left:
                    queue.append(current_node.left)
                if current_node and current_node.right:
                    queue.append(current_node.right)
            if len(queue):
                right_most.append(queue[-1].val)
        return right_most