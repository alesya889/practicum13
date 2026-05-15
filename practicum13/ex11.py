board = []

for _ in range(9):
    row = input().split()
    board.append(row)

valid = True

for line in range(9):
    seen = set()

    for column in range(9):
        cell = board[line][column]
        if cell != ".":
            if cell in seen:
                valid = False
                break
            seen.add(cell)

    if not valid:
        break

if valid:
    for column in range(9):
        seen = set()

        for line in range(9):
            cell = board[line][column]
            if cell != ".":
                if cell in seen:
                    valid = False
                    break
                seen.add(cell)

        if not valid:
            break

if valid:

    for block_row in range(0, 9, 3):
        for block_col in range(0, 9, 3):
            seen = set()
            for i in range(block_row, block_row + 3):
                for j in range(block_col, block_col + 3):
                    cell = board[i][j]
                    if cell != ".":
                        if cell in seen:
                            valid = False
                            break
                        seen.add(cell)
                if not valid:
                    break
            if not valid:
                break
        if not valid:
            break

print(valid)