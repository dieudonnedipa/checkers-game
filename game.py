import random
import pygame
from board import Board
from constants import WHITE, BLACK, ROWS, COLS, SQUARE_SIZE
from colors import GREEN_HIGHLIGHT

class Game:
    def __init__(self, win, vs_ai=False, player_color=WHITE):
        self.win = win
        self.vs_ai = vs_ai
        self.player_color = player_color
        self._init()

    def _init(self):
        self.selected = None
        self.board = Board()
        self.turn = WHITE
        self.valid_moves = {}

    def reset(self):
        self._init()

    def select(self, row, col):
        if self.vs_ai and self.turn != self.player_color:
            return False

        if self.selected:
            result = self._move(row, col)
            if result:
                return True
            else:
                self.selected = None
                self.valid_moves = {}
                return self.select(row, col)
        
        piece = self.board.get_piece(row, col)
        if piece != 0 and piece.color == self.turn:
            self.selected = piece
            self.valid_moves = self.board.get_valid_moves(piece)
            return True
        return False
    
    def _move(self, row, col):
        if self.selected and (row, col) in self.valid_moves:
            skipped_pieces = self.valid_moves[(row, col)]
            self.board.move(self.selected, row, col)

            if skipped_pieces:
                self.board.remove(skipped_pieces)
                self.valid_moves = self.board.get_valid_moves(self.selected)
                if not any(self.valid_moves.values()):
                    self.change_turn()
            else:
                self.change_turn()
            return True
        return False
    
    def change_turn(self):
        self.valid_moves = {}
        self.selected = None
        self.turn = BLACK if self.turn == WHITE else WHITE

    def ai_move(self):
        all_moves = self.get_all_valid_moves(self.turn)
        if not all_moves:
            return

        capture_moves = []
        normal_moves = []

        for piece_pos, moves in all_moves.items():
            for move_pos, skipped in moves.items():
                if skipped:
                    capture_moves.append((piece_pos, move_pos, skipped))
                else:
                    normal_moves.append((piece_pos, move_pos, skipped))

        if capture_moves:
            piece_pos, move_pos, skipped = random.choice(capture_moves)
        else:
            piece_pos, move_pos, skipped = random.choice(normal_moves)

        piece = self.board.get_piece(*piece_pos)
        self.board.move(piece, *move_pos)
        if skipped:
            self.board.remove(skipped)

            new_moves = self.board.get_valid_moves(piece)
            multi_captures = {pos: sk for pos, sk in new_moves.items() if sk}
            if multi_captures:
                move_pos, skipped = random.choice(list(multi_captures.items()))
                self.board.move(piece, *move_pos)
                if skipped:
                    self.board.remove(skipped)

        self.change_turn()

    def draw_valid_moves(self, moves):
        for move in moves:
            row, col = move
            x = col * SQUARE_SIZE + SQUARE_SIZE // 2
            y = row * SQUARE_SIZE + SQUARE_SIZE // 2
            pygame.draw.circle(self.win, GREEN_HIGHLIGHT, (x, y), 15)

    def update(self):
        self.board.draw(self.win)
        if self.selected:
            self.draw_valid_moves(self.valid_moves)
        pygame.display.update()

    def get_all_valid_moves(self, color):
        all_player_moves = {}
        for row in range(ROWS):
            for col in range(COLS):
                piece = self.board.get_piece(row, col)
                if piece != 0 and piece.color == color:
                    valid_moves = self.board.get_valid_moves(piece)
                    if valid_moves:
                        all_player_moves[(piece.row, piece.col)] = valid_moves
        return all_player_moves
    
    def check_winner(self):
        if self.board.white_left <= 0:
            return BLACK
        elif self.board.black_left <= 0:
            return WHITE
        
        white_has_moves = bool(self.get_all_valid_moves(WHITE))
        black_has_moves = bool(self.get_all_valid_moves(BLACK))

        if not white_has_moves and self.turn == WHITE:
            return BLACK
        elif not black_has_moves and self.turn == BLACK:
            return WHITE
        return None
