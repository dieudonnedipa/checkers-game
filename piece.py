import pygame
from constants import *
from colors import *

class Piece:
    PADDING = 10
    OUTLINE = 2

    def __init__(self, row, col, color):
        self.row = row
        self.col = col
        self.color = color
        self.king = False

        self.direction = -1 if self.color == WHITE else 1

        self.x = 0
        self.y = 0
        self.calc_pos()
    
    def calc_pos(self):
        self.x = SQUARE_SIZE * self.col + SQUARE_SIZE // 2
        self.y = SQUARE_SIZE * self.row + SQUARE_SIZE // 2

    def make_king(self):
        self.king = True

    def draw(self, win):
        radius = SQUARE_SIZE // 2 - self.PADDING
        pygame.draw.circle(win, GREY, (self.x, self.y), radius + self.OUTLINE)
        pygame.draw.circle(win, self.color, (self.x, self.y), radius)

        if self.king:
            try:
                crown = pygame.image.load('crown.png')
                crown = pygame.transform.scale(crown, (18,18))
                win.blit(crown, (self.x - crown.get_width()//2, self.y - crown.get_height()//2))
            except pygame.error:
                font = pygame.font.Font(None, 24)
                text = font.render("K", True, BLACK if self.color == WHITE else WHITE)
                text_rect = text.get_rect(center=(self.x, self.y))
                win.blit(text, text_rect)

    def move(self, row, col):
        self.row = row
        self.col = col
        self.calc_pos()

