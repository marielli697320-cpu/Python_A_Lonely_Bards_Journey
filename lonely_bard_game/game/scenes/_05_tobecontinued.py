import pygame
from game.core.display import load_image, WIDTH, HEIGHT

class ToBeContinuedScene:
    # -------------------------------------------------
    # INITIALIZE
    # -------------------------------------------------
    def __init__(self, screen):
        self.screen = screen

        # Background
        self.background = load_image(
            "tobecontinued.png",
            scale_to=(WIDTH, HEIGHT)
        )

        # Fonts
        self.font = pygame.font.SysFont("Georgia", 36)

        # Buttons
        self.play_again_rect = pygame.Rect(WIDTH // 2 - 160, HEIGHT - 220, 320, 60)
        self.quit_rect       = pygame.Rect(WIDTH // 2 - 160, HEIGHT - 140, 320, 60)

    # -------------------------------------------------
    # Optional start hook (safe to include)
    # -------------------------------------------------
    def start(self):
        pass

    # -------------------------------------------------
    # UPDATE
    # -------------------------------------------------
    def update(self, events, mouse_pos, dt):
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # Reset game if play again clicked
                if self.play_again_rect.collidepoint(mouse_pos):
                    return "title"   # restart game
                # Quit game if quit clicked
                if self.quit_rect.collidepoint(mouse_pos):
                    return "quit"

        return None

    # -------------------------------------------------
    # DRAW
    # -------------------------------------------------
    def draw(self, screen):
        screen.blit(self.background, (0, 0))

        # Buttons
        pygame.draw.rect(screen, (200, 220, 200), self.play_again_rect, border_radius=12)
        pygame.draw.rect(screen, (220, 180, 180), self.quit_rect, border_radius=12)
        # Text
        play_text = self.font.render("Play Again", True, (0, 0, 0))
        quit_text = self.font.render("Quit", True, (0, 0, 0))
        # Center text
        screen.blit(
            play_text,
            play_text.get_rect(center=self.play_again_rect.center)
        )
        screen.blit(
            quit_text,
            quit_text.get_rect(center=self.quit_rect.center)
        )
