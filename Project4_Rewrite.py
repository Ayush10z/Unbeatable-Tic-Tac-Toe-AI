import sys
import pygame
import numpy as np

# Colours
WHITE = (255, 255, 255)
BG = (180, 180, 180)
LINE = (50, 50, 50)
RED = (255, 0, 0)
GREEN = (0, 200, 0)

# Properties and sizes
WIDTH = 800
HEIGHT = 600
LINE_WIDTH = 5
BOARD_ROWS = 3
BOARD_COLS = 3
SQUARE_SIZE = WIDTH // BOARD_COLS
CIRCLE_RADIUS = SQUARE_SIZE // 3
CIRCLE_WIDTH = 15
CROSS_WIDTH = 25

# Game window
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe - Unbeatable")
screen.fill(BG)

# 0 = empty, 1 = human (X / circle), 2 = AI (O / cross)
board = np.zeros((BOARD_ROWS, BOARD_COLS), dtype=int)


def draw_lines():
    screen.fill(BG)
    for i in range(1, BOARD_ROWS):
        pygame.draw.line(screen, LINE, (0, SQUARE_SIZE * i), (WIDTH, SQUARE_SIZE * i), LINE_WIDTH)
    for i in range(1, BOARD_COLS):
        pygame.draw.line(screen, LINE, (SQUARE_SIZE * i, 0), (SQUARE_SIZE * i, HEIGHT), LINE_WIDTH)


def draw_figures():
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            center_x = int(col * SQUARE_SIZE + SQUARE_SIZE // 2)
            center_y = int(row * SQUARE_SIZE + SQUARE_SIZE // 2)

            if board[row][col] == 1:
                pygame.draw.circle(screen, RED, (center_x, center_y), CIRCLE_RADIUS, CIRCLE_WIDTH)
            elif board[row][col] == 2:

                pygame.draw.line(screen, GREEN,
                                 (col * SQUARE_SIZE + SQUARE_SIZE // 4, row * SQUARE_SIZE + SQUARE_SIZE // 4),
                                 (col * SQUARE_SIZE + 3 * SQUARE_SIZE // 4, row * SQUARE_SIZE + 3 * SQUARE_SIZE // 4),
                                 CROSS_WIDTH)
                pygame.draw.line(screen, GREEN,
                                 (col * SQUARE_SIZE + 3 * SQUARE_SIZE // 4, row * SQUARE_SIZE + SQUARE_SIZE // 4),
                                 (col * SQUARE_SIZE + SQUARE_SIZE // 4, row * SQUARE_SIZE + 3 * SQUARE_SIZE // 4),
                                 CROSS_WIDTH)


def available_square(row, col):
    return board[row][col] == 0


def is_board_full(check_board=board):
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if check_board[row][col] == 0:
                return False
    return True


def check_win(player, check_board=board):
    for row in range(BOARD_ROWS):
        if np.all(check_board[row] == player):
            return True
    for col in range(BOARD_COLS):
        if np.all(check_board[:, col] == player):
            return True
    if np.all(np.diag(check_board) == player):
        return True
    if np.all(np.diag(np.fliplr(check_board)) == player):
        return True
    return False


# Minimax: AI is player 2 (maximizing).
def minimax(minimax_board, depth, is_maximizing):
    if check_win(2, minimax_board):
        return 10 - depth
    if check_win(1, minimax_board):
        return depth - 10
    if is_board_full(minimax_board):
        return 0

    if is_maximizing:
        best_score = -1000
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if minimax_board[row][col] == 0:
                    minimax_board[row][col] = 2
                    score = minimax(minimax_board, depth + 1, False)
                    minimax_board[row][col] = 0
                    best_score = max(best_score, score)
        return best_score
    else:
        best_score = 1000
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if minimax_board[row][col] == 0:
                    minimax_board[row][col] = 1
                    score = minimax(minimax_board, depth + 1, True)
                    minimax_board[row][col] = 0
                    best_score = min(best_score, score)
        return best_score


def best_move():
    best_score = -1000
    move = (-1, -1)
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 0:
                board[row][col] = 2
                score = minimax(board, 0, False)
                board[row][col] = 0
                if score > best_score:
                    best_score = score
                    move = (row, col)
    return move


def restart():
    screen.fill(BG)
    draw_lines()
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            board[row][col] = 0


draw_lines()

HUMAN = 1
AI = 2
turn = HUMAN
game_over = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over and turn == HUMAN:
            mouseX = event.pos[0] // SQUARE_SIZE
            mouseY = event.pos[1] // SQUARE_SIZE

            if available_square(mouseY, mouseX):
                board[mouseY][mouseX] = HUMAN
                if check_win(HUMAN):
                    game_over = True
                elif is_board_full():
                    game_over = True
                else:
                    turn = AI

        # AI plays its move
        if turn == AI and not game_over:
            row, col = best_move()
            if row != -1:
                board[row][col] = AI
                if check_win(AI):
                    game_over = True
                elif is_board_full():
                    game_over = True
                else:
                    turn = HUMAN

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                restart()
                turn = HUMAN
                game_over = False

    draw_figures()
    pygame.display.update()
