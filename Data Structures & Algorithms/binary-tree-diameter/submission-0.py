# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter = 0

        def dfs(node):
            if not node:
                return 0

            left_dia = dfs(node.left)
            right_dia = dfs(node.right)

            self.diameter = max(self.diameter, left_dia + right_dia)

            return 1 + max(left_dia, right_dia)

        dfs(root)

        return self.diameter     
        