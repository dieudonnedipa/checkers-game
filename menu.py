import pygame
from constants import WIDTH, HEIGHT, WHITE, BLACK

pygame.font.init()
FONT = pygame.font.Font(None, 48)

def draw_text(surface, text, pos, color=WHITE):
    render = FONT.render(text, True, color)
    rect = render.get_rect(center=pos)
    surface.blit(render, rect)
    return rect

def main_menu(win):
    clock = pygame.time.Clock()
    while True:
        win.fill(BLACK)
        draw_text(win, "CHECKERS", (WIDTH//2, 100))

        play_friend = draw_text(win, "1. Play vs Friend", (WIDTH//2, 200))
        play_ai = draw_text(win, "2. Play vs Computer", (WIDTH//2, 280))
        quit_game = draw_text(win, "3. Quit", (WIDTH//2, 360))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                if play_friend.collidepoint(x, y):
                    return "friend"
                elif play_ai.collidepoint(x, y):
                    return "ai"
                elif quit_game.collidepoint(x, y):
                    return "quit"
        
        clock.tick(60)

def choose_color(win):
    clock = pygame.time.Clock()
    while True:
        win.fill(BLACK)
        draw_text(win, "Choose your color", (WIDTH//2, 150))
        white_btn = draw_text(win, "Play as White", (WIDTH//2, 250))
        black_btn = draw_text(win, "Play as Black", (WIDTH//2, 320))

        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                if white_btn.collidepoint(x, y):
                    return WHITE
                elif black_btn.collidepoint(x, y):
                    return BLACK
        clock.tick(60)

def end_screen(win, winner_color):
    clock = pygame.time.Clock()
    while True:
        win.fill(BLACK)
        text = "Whites win!" if winner_color == WHITE else "Blacks win!"
        draw_text(win, text, (WIDTH//2, 200))

        replay = draw_text(win, "Play Again", (WIDTH//2, 300))
        quit_game = draw_text(win, "Quit", (WIDTH//2, 380))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                if replay.collidepoint(x, y):
                    return "replay"
                elif quit_game.collidepoint(x, y):
                    return "quit"
        clock.tick(60)
