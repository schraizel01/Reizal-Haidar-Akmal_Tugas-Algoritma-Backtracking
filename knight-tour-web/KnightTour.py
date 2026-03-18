N = 8
dx = [2,1,-1,-2,-2,-1,1,2]
dy = [1,2,2,1,-1,-2,-2,-1]

count = 0  

def is_safe(x, y, board):
    return 0 <= x < N and 0 <= y < N and board[x][y] == -1

def solve(x, y, move, board):
    global count
    count += 1  

    if move == N*N:
        return True

    for i in range(8):
        nx = x + dx[i]
        ny = y + dy[i]

        if is_safe(nx, ny, board):
            board[nx][ny] = move
            if solve(nx, ny, move+1, board):
                return True
            board[nx][ny] = -1  # backtrack

    return False

def get_knight_tour():
    global count
    count = 0
    board = [[-1 for _ in range(N)] for _ in range(N)]
    board[0][0] = 0
    solve(0, 0, 1, board)
    indices = list(range(N))
    return board, count, indices