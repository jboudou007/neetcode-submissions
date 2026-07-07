"""
Buila a TrieNode:
    which will have children
    will also have an end_of_word bool
    will also have a corresponding word at the node

Build a Trie:
    which will be made of TrieNode objects

    define an insert function which will take words as parameters
        for each word in words
            start at root node
            for each char in word
                if a character is not in the node's children
                    create a node at the character
                move to the next node
            update the end of word    
            upadte the node's word         
    
    define a traverse function which will take a node

"""
class TrieNode:
    def __init__(self):
        self.children = {}
        self.end_of_word = False
        self.word = "" 

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, words):
        for word in words:
            node = self.root
            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()
                node = node.children[char]
            node.end_of_word = True
            node.word = word   



class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = Trie()
        trie.insert(words)

        rows = len(board)
        cols = len(board[0])

        visited = set()
        result = []

        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        def dfs(node, row, col):
            char = board[row][col]
            if char not in node.children:
                return 
           
            node = node.children[char]

            if node.end_of_word:
                result.append(node.word)
                node.end_of_word = False

            visited.add((row, col))    

            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                    dfs(node, nr, nc)   

            visited.remove((row, col))

        for row in range(rows):
            for col in range(cols):
                dfs(trie.root, row, col)    

        return result        

        