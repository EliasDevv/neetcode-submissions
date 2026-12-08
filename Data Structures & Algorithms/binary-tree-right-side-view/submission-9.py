# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        queue = deque()
        solution = []

        if root:
            queue.append(root)
        else:
            return solution

        while queue:
            level = len(queue)

            for i in range(level):
                item = queue.popleft()
                if i == level-1:
                    solution.append(item.val)
                if item.left:
                    queue.append(item.left)
                if item.right:
                    queue.append(item.right)
        return solution
            





