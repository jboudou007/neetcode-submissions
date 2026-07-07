class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = len(board)
        cols = len(board[0])
        #check valid row
        for i in range(rows):
            s = set()
            for j in range(cols):
                cell = board[i][j]
                if cell != '.':
                    if cell in s:
                        return False
                    else:
                        s.add(cell)

        #check valid col
        for j in range(cols):
            s = set()
            for i in range(rows):
                cell = board[i][j]
                if cell != '.':
                    if cell in s:
                        return False
                    else:
                        s.add(cell)
        #check valid box

        boxes = [(0, 0), (0, 3), (0, 6),
                (3, 0), (3, 3), (3, 6),
                (6, 0), (6, 3), (6, 6)]

        for i, j in boxes:
            s = set()
            for row in range(i, i + 3):
                for col in range(j, j + 3):
                    cell = board[row][col]
                    if cell != '.':
                        if cell in s:
                            return False
                        else:
                            s.add(cell)   

        return True                    
        