class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        valid = set()
        n = len(board)

        for i in range(n):
            for j in range(n):
                if board[i][j] == ".":
                    continue
                if board[i][j] in valid:
                    return False
                else: 
                    valid.add(board[i][j])
            valid.clear()

        for i in range(n):
            for j in range(n):
                if board[j][i] == ".":
                    continue
                if board[j][i] in valid:
                    return False
                else: 
                    valid.add(board[j][i])
            valid.clear()

        for i in range(0,9,3):
            for j in range(0,9,3):
                for row in range(i, i+3):
                    for col in range(j, j+3):
                        if board[row][col] == ".":
                            continue
                        if board[row][col] in valid:
                            return False
                        else:
                            valid.add(board[row][col])
                valid.clear()
        return True
