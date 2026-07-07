# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def traverse(parent, child1, child2):
            current = parent

            if child1.val < current.val and child2.val < current.val:
                return traverse(current.left, child1, child2)
            
            if child1.val > current.val and child2.val > current.val:
                return traverse(current.right, child1, child2)

            else:
                return current

        return traverse(root, p, q)        

                      