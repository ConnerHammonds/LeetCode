# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
      if not root:
        return 0
      else:
        left_element = self.maxDepth(root.left)
        right_element = self.maxDepth(root.right)
        return max(left_element, right_element) + 1 


