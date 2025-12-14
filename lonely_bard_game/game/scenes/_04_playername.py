import pygame
from game.core.display import load_image, WIDTH, HEIGHT
from game.core.state import state
from game.ui.textbox import TextBox

# Create player name scene
class PlayerNameScene:
    # -----------------------------
    # INITIALIZE
    # -----------------------------
    def __init__(self, screen):
        # Define initial variables and load assets
        self.bg_intro = load_image("begin1.png", scale_to=(WIDTH, HEIGHT))
        self.bg_after_instrument = load_image("begin1.png", scale_to=(WIDTH, HEIGHT))
        self.background = self.bg_intro
        self.textbox = TextBox(height_ratio=0.25)

        self.screen = screen
        self.finished = False

        #Font for buttons and text
        self.font = pygame.font.SysFont("Georgia", 36)
        self.button_font = pygame.font.SysFont("Georgia", 32)

        #Yes or Back buttons
        self.yes_rect = pygame.Rect(760, 820, 180, 60)
        self.back_rect = pygame.Rect(980, 820, 180, 60)

    # -------------------------------------------------
    # Starting behavior
    # ---------------------------------------------------------
    def start(self):
    # If instrument already chosen, switch background
        if state.selected_instrument is not None:
            self.background = self.bg_after_instrument
        else:
            self.background = self.bg_intro

        # ------ Dialogue lines for the scene ------
        self.dialogue = [
            "As you breathe in your new yet strangely familiar surroundings, you wonder what else you may have forgotten.\nA loved one? A purpose? A name?",
            "A Name...",
            "What is my name?... Do I even have one?"
        ]
        # Initialize dialogue index and mode
        self.dialogue_index = 0
        self.mode = "dialogue"
        self.player_name = ""
        self.show_current_line()
        # set first dialogue line using show_current_line
        self.textbox.set_text(self.dialogue[0])

    # Show current dialogue line or switch to input mode
    def show_current_line(self):
        if self.dialogue_index < len(self.dialogue):
            self.textbox.set_text(self.dialogue[self.dialogue_index])
        else:
            self.mode = "input"
            self.textbox.set_text("Enter your name:")
    # ---------------------------------------------------------
    # UPDATE
    # ---------------------------------------------------------
    def update(self, events, mouse_pos, dt):
        self.textbox.update(dt, events)

        # -- Dialogue Mode --
        if self.mode == "dialogue":
            for event in events:
                if event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                    if self.textbox.is_done():
                        self.dialogue_index += 1

                        if self.dialogue_index < len(self.dialogue):
                            self.textbox.set_text(self.dialogue[self.dialogue_index])
                        else:
                            self.mode = "input"
                            self.textbox.set_text("Enter your name:")

        # -- Input Mode --
        elif self.mode == "input":
            for event in events:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN and self.player_name.strip():
                        self.mode = "confirm"
                        self.textbox.set_text(f"Is '{self.player_name}' correct?")
                    elif event.key == pygame.K_BACKSPACE:
                        self.player_name = self.player_name[:-1]
                    else:
                        if len(event.unicode) == 1 and len(self.player_name) < 16:
                            self.player_name += event.unicode

        # -- Confirm Mode --
        elif self.mode == "confirm":
            for event in events:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.yes_rect.collidepoint(mouse_pos):
                        state.player_name = self.player_name.strip()
                        return "next_scene"

                    if self.back_rect.collidepoint(mouse_pos):
                        self.mode = "input"
                        self.textbox.set_text("Enter your name:")

        return None
    # ------------------------------------------------
    # DRAW
    # ------------------------------------------------
    def draw(self, screen):
        screen.blit(self.background, (0, 0))
        self.textbox.draw(screen)

        # Name typing
        if self.mode in ("input", "confirm"):
            name_surface = self.font.render(self.player_name, True, (240, 240, 255))
            screen.blit(name_surface, (WIDTH // 2 - name_surface.get_width() // 2, 700))

        # Confirm buttons
        if self.mode == "confirm":
            pygame.draw.rect(screen, (180, 220, 180), self.yes_rect, border_radius=10)
            pygame.draw.rect(screen, (220, 180, 180), self.back_rect, border_radius=10)

            yes_text  = self.button_font.render("Yes", True, (0, 0, 0))
            back_text = self.button_font.render("Back", True, (0, 0, 0))

            screen.blit(yes_text,  yes_text.get_rect(center=self.yes_rect.center))
            screen.blit(back_text, back_text.get_rect(center=self.back_rect.center))

            