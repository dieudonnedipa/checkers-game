import pygame
from constants import *
from piece import Piece
from colors import *

class Board:
    def __init__(self):
        self.board = []
        self.white_left = self.black_left = 20
        self.white_kings = self.black_kings = 0
        self.create_board()

    def draw_squares(self, win):
        win.fill(GREY)
        for row in range(ROWS):
            for col in range(COLS):
                if (row + col) % 2 == 1:
                    pygame.draw.rect(win, BROWN, (col*SQUARE_SIZE, row*SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

    def create_board(self):
        for row in range(ROWS):
            self.board.append([])
            for col in range(COLS):
                if (row + col) % 2 == 1:
                    if row < 4:
                        self.board[row].append(Piece(row, col, BLACK))
                    elif row > 5:
                        self.board[row].append(Piece(row, col, WHITE))
                    else:
                        self.board[row].append(0)
                else:
                    self.board[row].append(0)

    def get_piece(self, row, col):
        if 0 <= row < ROWS and 0 <= col < COLS:
            return self.board[row][col]
        return 0
    
    def move(self, piece, row, col):
        self.board[piece.row][piece.col] = 0
        self.board[row][col] = piece
        piece.move(row, col)

        if (row == 0 and piece.color == WHITE) or (row == ROWS-1 and piece.color == BLACK):
            if not piece.king:
                piece.make_king()
                if piece.color == WHITE:
                    self.white_kings += 1
                else:
                    self.black_kings += 1

    def remove(self, pieces):
        for piece in pieces:
            if piece != 0:
                self.board[piece.row][piece.col] = 0
                if piece.color == WHITE:
                    self.white_left -= 1
                else:
                    self.black_left -= 1

    def get_valid_moves(self, piece):
        moves = {}

        if not piece.king:
            self._check_normal_moves_and_captures(piece.row, piece.col, piece.direction, piece.color, moves)
        else:
            self._check_king_moves_and_captures(piece.row, piece.col, 1, piece.color, moves)
            self._check_king_moves_and_captures(piece.row, piece.col, -1, piece.color, moves)
        
        return moves
    
    def _check_normal_moves_and_captures(self, r, c, direction, color, moves):
        for col_offset in [-1, 1]:
            new_r, new_c = r + direction, c + col_offset
            if 0 <= new_r < ROWS and 0 <= new_c < COLS:
                target_piece = self.board[new_r][new_c]
                if target_piece == 0:
                    moves[(new_r, new_c)] = []
                elif target_piece.color != color:
                    capture_r, capture_c = r + direction*2, c + col_offset*2
                    if 0 <= capture_r < ROWS and 0 <= capture_c < COLS and self.board[capture_r][capture_c] == 0:
                        moves[(capture_r, capture_c)] = [target_piece]

    def _check_king_moves_and_captures(self, r, c, row_direction, color, moves):
        for col_direction in [-1, 1]:
            current_r, current_c = r + row_direction, c + col_direction
            skipped = []
            while 0 <= current_r < ROWS and 0 <= current_c < COLS:
                target_piece = self.board[current_r][current_c]

                if target_piece == 0:
                    if skipped:
                        moves[(current_r, current_c)] = list(skipped)
                    else:
                        moves[(current_r, current_c)] = []

                    if not skipped:
                        next_r, next_c = current_r + row_direction, current_c + col_direction
                        while 0 <= next_r < ROWS and 0 <= next_c < COLS and self.board[next_r][next_c] == 0:
                            moves[(next_r, next_c)] = []
                            next_r += row_direction
                            next_c += col_direction
                    else:
                        pass
                
                elif target_piece.color != color:
                    jump_r, jump_c = current_r + row_direction, current_c + col_direction
                    if 0 <= jump_r < ROWS and 0 <= jump_c < COLS and self.board[jump_r][jump_c] == 0:
                        moves[(jump_r, jump_c)] = list(skipped) + [target_piece]
                    break

                else:
                    break

                current_r += row_direction
                current_c += col_direction

    def draw(self, win):
        self.draw_squares(win)
        for row in range(ROWS):
            for col in range(COLS):
                piece = self.board[row][col]
                if piece != 0:
                    piece.draw(win)
