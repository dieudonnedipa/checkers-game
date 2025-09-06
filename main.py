import pygame
from constants import *
from game import Game
from menu import main_menu, end_screen, choose_color

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Checkers')

def get_row_col_from_mouse(pos):
    x, y = pos
    row = y // SQUARE_SIZE
    col = x // SQUARE_SIZE
    return row, col

def main():
    while True:
        choice = main_menu(WIN)
        if choice == "quit":
            break

        vs_ai = False
        player_color = WHITE
        if choice == "ai":
            player_color = choose_color(WIN)
            if player_color is None:
                break
            vs_ai = True

        run = True
        clock = pygame.time.Clock()
        game = Game(WIN, vs_ai=vs_ai, player_color=player_color)

        while run:
            clock.tick(60)

            if vs_ai and game.turn != player_color:
                pygame.time.delay(500)
                game.ai_move()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                    break

                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()
                    row, col = get_row_col_from_mouse(pos)
                    game.select(row, col)

            game.update()

            winner = game.check_winner()
            if winner:
                action = end_screen(WIN, winner)
                if action == "replay":
                    run = False
                elif action == "quit":
                    pygame.quit()
                    return

    pygame.quit()

if __name__ == "__main__":
    main()
