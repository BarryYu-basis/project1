import random
# test
ROWS = 9
COLS = 9
MINES = 10

# 8 个方向
DIRS = [(-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)]


def create_board():
    return [[0 for _ in range(COLS)] for _ in range(ROWS)]


def place_mines(board):
    count = 0
    while count < MINES:
        r = random.randint(0, ROWS - 1)
        c = random.randint(0, COLS - 1)
        if board[r][c] != -1:
            board[r][c] = -1
            count += 1


def calculate_numbers(board):
    for r in range(ROWS):
        for c in range(COLS):
            if board[r][c] == -1:
                continue
            mines = 0
            for dr, dc in DIRS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < ROWS and 0 <= nc < COLS:
                    if board[nr][nc] == -1:
                        mines += 1
            board[r][c] = mines


def print_board(board):
    cell_width = 3

    # 打印列号
    print(" " * 5, end="")
    for c in range(COLS):
        print(f"{c:^{cell_width}}", end=" ")
    print()

    # 打印每一行
    for r in range(ROWS):
        print(f"{r:>2} |", end=" ")
        for c in range(COLS):
            print(f"{board[r][c]:^{cell_width}}", end=" ")
        print()



def reveal(board, display, r, c):
    if display[r][c] != '■':
        return

    display[r][c] = board[r][c]

    if board[r][c] == 0:
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS:
                reveal(board, display, nr, nc)


def check_win(display):
    opened = 0
    for r in range(ROWS):
        for c in range(COLS):
            if display[r][c] != '■':
                opened += 1
    return opened == ROWS * COLS - MINES


def main():
    board = create_board()
    place_mines(board)
    calculate_numbers(board)

    display = [['■' for _ in range(COLS)] for _ in range(ROWS)]

    while True:
        print_board(display)
        try:
            r, c = map(int, input("输入 row col: ").split())
        except:
            print("输入格式错误")
            continue

        if not (0 <= r < ROWS and 0 <= c < COLS):
            print("越界了")
            continue

        if board[r][c] == -1:
            print("💥 你踩到雷了，游戏结束")
            for i in range(ROWS):
                for j in range(COLS):
                    if board[i][j] == -1:
                        display[i][j] = '*'
            print_board(display)
            break

        reveal(board, display, r, c)

        if check_win(display):
            print_board(display)
            print("🎉 恭喜，你赢了！")
            break


if __name__ == "__main__":
    main()
