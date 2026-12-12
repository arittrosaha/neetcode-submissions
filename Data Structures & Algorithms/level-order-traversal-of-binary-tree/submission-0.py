from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        levels = []
        queue = deque([(root, 0)])
        while queue:
            current_node, current_level = queue.popleft()
            if current_node:
                if len(levels) == current_level:
                    levels.append([
                        current_node.val
                    ])
                else:
                    levels[current_level].append(current_node.val)
                
                if current_node.left:
                    queue.append((current_node.left, current_level+1))
                if current_node.right:
                    queue.append((current_node.right, current_level+1))
        return levels
