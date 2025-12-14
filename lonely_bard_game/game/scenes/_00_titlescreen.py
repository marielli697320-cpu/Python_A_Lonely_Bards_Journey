import pygame
from game.core.display import load_image
from game.core.display import WIDTH, HEIGHT


class TitleScreenScene:
    # -------------------------------------------------
    # INITIALIZE
    # -------------------------------------------------
    def __init__(self, screen):
        self.screen = screen

        # Animated background frames index
        self.frames = [
            pygame.transform.scale(load_image("intro_background1.png"), (WIDTH, HEIGHT)),
            pygame.transform.scale(load_image("intro_background2.png"), (WIDTH, HEIGHT)),
        ]
        # Animation state
        self.current_frame = 0
        self.frame_timer = 0
        self.frame_delay = 500  # ms

        # Fonts
        self.title_font = pygame.font.SysFont("Georgia", 90, bold=True)
        self.button_font = pygame.font.SysFont("Georgia", 48)

        # Buttons
        self.start_rect = pygame.Rect(WIDTH // 2 - 150, HEIGHT // 2 + 100, 300, 70)
        self.quit_rect  = pygame.Rect(WIDTH // 2 - 150, HEIGHT // 2 + 190, 300, 70)
    # -------------------------------------------------
    # Starting behavior
    # -------------------------------------------------
    def start(self):
        self.frame_timer = 0
        self.current_frame = 0
       
    # -------------------------------------------------
    # UPDATE
    # -------------------------------------------------
    def update(self, events, mouse_pos, dt):
        # Animate background
        self.frame_timer += dt
        if self.frame_timer >= self.frame_delay:
            self.current_frame = (self.current_frame + 1) % len(self.frames)
            self.frame_timer = 0
        #If player clicks start or quit
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return "begin"
                if event.key == pygame.K_ESCAPE:
                    return "quit"
            # Mouse click events
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.start_rect.collidepoint(mouse_pos):
                    return "begin"
                if self.quit_rect.collidepoint(mouse_pos):
                    return "quit"

        return None

    # -------------------------------------------------
    # DRAW
    # -------------------------------------------------
    def draw(self, screen):
        # Background
        screen.blit(self.frames[self.current_frame], (0, 0))

        # Title
        title_text = self.title_font.render(
            "A Lonely Bard's Journey", True, (240, 210, 255)
        )
        screen.blit(
            title_text,
            (WIDTH // 2 - title_text.get_width() // 2, HEIGHT // 4)
        )

        # Buttons
        mouse_pos = pygame.mouse.get_pos()
        start_hover = self.start_rect.collidepoint(mouse_pos)
        quit_hover  = self.quit_rect.collidepoint(mouse_pos)

        start_color = (190, 210, 255) if start_hover else (130, 140, 165)
        quit_color  = (255, 170, 170) if quit_hover else (140, 100, 100)

        pygame.draw.rect(screen, start_color, self.start_rect, border_radius=12)
        pygame.draw.rect(screen, quit_color,  self.quit_rect,  border_radius=12)

        start_text = self.button_font.render("Start", True, (0, 0, 0))
        quit_text  = self.button_font.render("Quit",  True, (0, 0, 0))

        screen.blit(start_text, start_text.get_rect(center=self.start_rect.center))
        screen.blit(quit_text,  quit_text.get_rect(center=self.quit_rect.center))
