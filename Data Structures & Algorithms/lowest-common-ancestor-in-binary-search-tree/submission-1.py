# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def traverse(parent, child1, child2):
            
            if child1.val < parent.val and child2.val < parent.val:
                return traverse(parent.left, child1, child2)
            
            if child1.val > parent.val and child2.val > parent.val:
                return traverse(parent.right, child1, child2)

            else:
                return parent

        return traverse(root, p, q)        

                      