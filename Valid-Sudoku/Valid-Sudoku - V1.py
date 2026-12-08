class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        for row in range(9):
            seen: dict[str, list[bool]] = {
                "row": [False] * 9,
                "col": [False] * 9,
                "box": [False] * 9
            }
            for col in range(9):
                # by row
                if board[row][col] != ".":
                    digit: int = int(board[row][col])
                    if seen["row"][digit - 1]:
                        return False
                    seen["row"][digit - 1] = True
                # by col
                if board[col][row] != ".":
                    digit: int = int(board[col][row])
                    if seen["col"][digit - 1]:
                        return False
                    seen["col"][digit - 1] = True
                # by box
                box_row: int = (col // 3) + ((row // 3) * 3)
                box_col: int = (col % 3) + ((row % 3) * 3)
                if board[box_row][box_col] != ".":
                    digit: int = int(board[box_row][box_col])
                    if seen["box"][digit - 1]:
                        return False
                    seen["box"][digit - 1] = True
        return True


if __name__ == "__main__":
    board: list[list[str]] = [["1","2",".",".","3",".",".",".","."],
                              ["4",".",".","5",".",".",".",".","."],
                              [".","9","8",".",".",".",".",".","3"],
                              ["5",".",".",".","6",".",".",".","4"],
                              [".",".",".","8",".","3",".",".","5"],
                              ["7",".",".",".","2",".",".",".","6"],
                              [".",".",".",".",".",".","2",".","."],
                              [".",".",".","4","1","9",".",".","8"],
                              [".",".",".",".","8",".",".","7","9"]]
    result = Solution().isValidSudoku(board)
    print(result)
