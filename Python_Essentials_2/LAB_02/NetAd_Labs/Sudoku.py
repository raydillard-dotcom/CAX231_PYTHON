
TARGET = list("123456789")


def is_valid_group(digits) -> bool:
    return sorted(digits) == TARGET


def is_valid_sudoku(rows: list[str]) -> bool:
    if len(rows) != 9:
        return False

    board = []
    for raw_row in rows:
        row = raw_row.strip()
        if len(row) != 9 or not all(ch in "123456789" for ch in row):
            return False
        board.append(list(row))

    # Check rows and columns
    for i in range(9):
        if not is_valid_group(board[i]):
            return False
        col = [board[r][i] for r in range(9)]
        if not is_valid_group(col):
            return False

    # Check 3x3 sub-squares
    for r0 in (0, 3, 6):
        for c0 in (0, 3, 6):
            block = [
                board[r0 + dr][c0 + dc]
                for dr in range(3)
                for dc in range(3)
            ]
            if not is_valid_group(block):
                return False

    return True


user_rows = [input() for _ in range(9)]
print("Yes" if is_valid_sudoku(user_rows) else "No")