"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return node

        old_to_new = {}

        def dfs1(node):
            if node in old_to_new:
                return 

            new_node = Node(val=node.val)
            old_to_new[node] = new_node
            for neighbor in node.neighbors:
                dfs1(neighbor)

        visited = set()
        
        def dfs2(node):
            if node in visited:
                return
            
            visited.add(node)
            new_node = old_to_new[node]
            for neighbor in node.neighbors:
                new_neighbor = old_to_new[neighbor]
                new_node.neighbors.append(new_neighbor)
                dfs2(neighbor)

        dfs1(node)
        dfs2(node)
        return old_to_new[node]

                    
        