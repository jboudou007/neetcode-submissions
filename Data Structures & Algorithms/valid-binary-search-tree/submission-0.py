# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def traverse(node, low, high):
            if not node:
                return True

            if not (low < node.val < high):
                return False    

            left_is_valid = traverse(node.left, low, node.val)
            right_is_valid = traverse(node.right, node.val, high)

            return left_is_valid and right_is_valid

        return traverse(root, float('-inf'), float('inf'))            

        