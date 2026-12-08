class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ROWS = len(board)
        COLS = len(board[0])

        for i in range(ROWS):
            rset = set()
            for j in range(COLS):
                if board[i][j] == '.':
                    continue
                if board[i][j] in rset:
                    return False
                rset.add(board[i][j])
        
        for j in range(COLS):
            cset = set()
            for i in range(ROWS):
                if board[i][j] == '.':
                    continue
                if board[i][j] in cset:
                    return False
                cset.add(board[i][j])
        
        for square in range(9):
            sqset = set()
            for i in range(3):
                for j in range(3):
                    row = (square % 3) * 3 + i
                    col = (square // 3) * 3 + j
                    if board[row][col] == '.':
                        continue
                    if board[row][col] in sqset:
                        return False
                    sqset.add(board[row][col])
        return True