"""
U: We are given a grid of words and we need to return True if a certain word is in the grid.. Else we return False

M: Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"
Output: true

P: We loop over each cell in the grid
        if the character at cell is equal to our first character in word:
            then we enter our backtracking function call
    We need a temporary path to keep track of the word we have so far
    For our backtracking function:
        The base is when our index is out of bound or 
        maybe the character at the current index is not equal to the character in word
            then we return

        if our path is equal to word then we return True
        
        Otherwise if exhausted all paths then we can return False
        We do all of this by calling our backtracking function in all directions     
I
R
E: Time O(k x 4^(m x n)) 
    Space: O(k)
"""
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        seen = set()

        def backtrack(row, col, index):
            if index == len(word):
                return True
            if row < 0 or row >= rows or col < 0 or col >= cols or board[row][col] != word[index] or (row,col) in seen:
                return False
           #do
            seen.add((row, col))
            result = backtrack(row + 1, col, index + 1) or backtrack(row - 1, col, index + 1) or backtrack(row, col + 1, index + 1) or backtrack(row, col - 1, index + 1)   
            #undo
            seen.remove((row, col))
            return result

           
        for row in range(rows):
            for col in range(cols):  #O(m x n)
                if board[row][col] == word[0]:
                    if backtrack(row, col, 0):  #
                        return True
        
                    

        return False


        