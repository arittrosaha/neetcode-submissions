class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            unique = set()
            for cell in row:
                if cell in unique:
                    return False
                if cell != ".":
                    unique.add(cell)
        
        for col in range(len(board[0])):
            unique = set()
            for row in board:
                if row[col] in unique:
                    return False
                if row[col] != ".":
                    unique.add(row[col])
        
        directions = [
                        [0, 0], [0, 1], [0, 2],
                        [1, 0], [1, 1], [1, 2], 
                        [2, 0], [2, 1], [2, 2]
                    ]
        threeByThree = [
                            [0, 0], [0, 3], [0, 6],
                            [3, 0], [3, 3], [3, 6],
                            [6, 0], [6, 3], [6, 6]
                        ]
        for r, c in threeByThree:
            unique = set()
            for dR, dC in directions:
                sR, sC = r+dR, c+dC
                if board[sR][sC] in unique:
                    return False
                if board[sR][sC] != ".":
                    unique.add(board[sR][sC])
        return True

            