import pygame
import sys

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Game Menu")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
LIGHT_GREY = (200, 200, 200)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)

font = pygame.font.Font(None, 50)
small_font = pygame.font.Font(None, 30)

class Button:
    def __init__(self, x, y, width, height, text, action):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.action = action
        self.color = GREEN
        self.hover_color = DARK_GREEN
        self.text_color = WHITE

    def draw(self, surface):
        if self.rect.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(surface, self.hover_color, self.rect)
        else:
            pygame.draw.rect(surface, self.color, self.rect)

        text_surface = font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.action()


def start_game():
    print("Starting a new game...")

def open_settings():
    print("Opening settings menu...")


def open_help():
    print("Opening help menu...")


def exit_game():
    print("Exiting game...")
    pygame.quit()
    sys.exit()


def main_menu():
    start_button = Button(300, 200, 200, 50, "Start", start_game)
    settings_button = Button(300, 270, 200, 50, "Settings", open_settings)
    help_button = Button(300, 340, 200, 50, "Help", open_help)
    exit_button = Button(300, 410, 200, 50, "Exit", exit_game)

    buttons = [start_button, settings_button, help_button, exit_button]

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_game()
            for button in buttons:
                button.handle_event(event)

        screen.fill(LIGHT_GREY)

        title_text = font.render("Main Menu", True, BLACK)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH / 2, 100))
        screen.blit(title_text, title_rect)

        for button in buttons:
            button.draw(screen)

        pygame.display.flip()



if __name__ == "__main__":
    main_menu()
