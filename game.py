import pygame
from board import Board
from constants import WHITE, BLACK, ROWS, COLS, SQUARE_SIZE
from colors import GREEN_HIGHLIGHT

class Game:
    def __init__(self, win):
        self._init()
        self.win = win

    def _init(self):
        self.selected = None
        self.board = Board()
        self.turn = WHITE
        self.valid_moves = {}

    def reset(self):
        self._init()

    def select(self, row, col):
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
            print(f"Selected piece at ({row}, {col}) with valid moves: {self.valid_moves}")
            return True
        return False
    
    def _move(self, row, col):
        if self.selected and (row, col) in self.valid_moves:
            skipped_pieces = self.valid_moves[(row, col)]
            self.board.move(self.selected, row, col)

            if skipped_pieces:
                self.board.remove(skipped_pieces)
                self.valid_moves = self.board.get_valid_moves(self.selected)
                additional_captures = any(self.valid_moves.values())
                if not additional_captures:
                    self.change_turn()
                else:
                    print("Multiple captures")
            else:
                self.change_turn()

            print(f"Moved piece to ({row}, {col})")
            return True
        else:
            print(f"Invalid move from {self.selected.row, self.selected.col} to {row, col}")
            return False
    
    def change_turn(self):
        self.valid_moves = {}
        self.selected = None
        self.turn = BLACK if self.turn == WHITE else WHITE
        print(f"It's {self.turn} turn")

    def draw_valid_moves(self, moves):
        for move in moves:
            row, col = move
            x = col * SQUARE_SIZE + SQUARE_SIZE // 2
            y = row * SQUARE_SIZE + SQUARE_SIZE // 2
            pygame.draw.circle(self.win, GREEN_HIGHLIGHT, (x,y), 15)

    def update(self):
        self.board.draw(self.win)
        if self.selected:
            self.draw_valid_moves(self.valid_moves)
        pygame.display.update()

        winner = self.check_winner()
        if winner:
            print(f"Game Over! {winner} wins!")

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
            print("White has no valid moves")
            return BLACK
        elif not black_has_moves and self.turn == BLACK:
            print("Black has no valid moves")
            return WHITE
        
        return None