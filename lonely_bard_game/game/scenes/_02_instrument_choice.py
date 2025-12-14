import pygame
from game.core.display import load_image, WIDTH, HEIGHT
from game.ui.textbox import TextBox
from game.core.state import state


class InstrumentChoiceScene:
    # ------------------------------------------------
    # INITIALIZE
    # ------------------------------------------------
    def __init__(self, screen):
        self.screen = screen
        # Load background image
        self.background = pygame.transform.scale(
            load_image("instrumentchoice.png"),
            (WIDTH, HEIGHT)
        )
        # Font for buttons and text
        self.font = pygame.font.SysFont("Georgia", 32)
        self.textbox = TextBox("", height_ratio=0.25)
        
        # Load instrument data positions and images
        self.instruments = {
            "Drums": self._make_instrument("drums.png", 400, 380),
            "Lute":  self._make_instrument("lute.png",  700, 380),
            "Flute": self._make_instrument("flute.png", 1000, 380),
            "Lyre":  self._make_instrument("lyre.png",  1300, 380),
        }
        # Confirmation buttons
        self.accept_rect = pygame.Rect(760, 820, 180, 60)
        self.back_rect = pygame.Rect(980, 820, 180, 60)

        #placeholder for selected instrument
        self.mode = "select"
        self.selected = None

    # Define instrument data image and position
    def _make_instrument(self, filename, x, y):
        base_image = pygame.transform.scale(
            load_image(filename),
            (180, 180)
        )
        hover_image = pygame.transform.scale(
            base_image,
            (200, 200)
        )

        rect = base_image.get_rect(center=(x, y))

        return {
            "image": base_image,
            "hover_image": hover_image,
            "rect": rect,
            "hover": False,
        }

    #-------------------------------------------------
    #Starting behavior
    #-------------------------------------------------
    def start(self):
        self.mode = "select"
        self.selected = None
        self.textbox.set_text("Choose your instrument...")

    # ------------------------------------------------
    # UPDATE
    # ------------------------------------------------
    def update(self, events, mouse_pos, dt):
        self.textbox.update(dt, events)

        # -- SELECT MODE --
        if self.mode == "select":
            for name, data in self.instruments.items():
                if data["rect"].collidepoint(mouse_pos):
                    data["hover"] = True
                    # Check for click to select instrument
                    for event in events:
                        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                            self.selected = name
                            self.mode = "confirm"
                            self.textbox.set_text(
                                f"Is the {self.selected} your choice?"
                            )
                else:
                    data["hover"] = False

        # -- CONFIRM MODE --
        elif self.mode == "confirm":
            for event in events:
                if event.type == pygame.MOUSEBUTTONDOWN:

                    # Left click = Accept or Back
                    if event.button == 1:
                        if self.accept_rect.collidepoint(mouse_pos):
                            state.selected_instrument = self.selected
                            return "play_instrument"

                        if self.back_rect.collidepoint(mouse_pos):
                            self.mode = "select"
                            self.selected = None
                            self.textbox.set_text("Choose your instrument...")

                    # Right click = Back
                    elif event.button == 3:
                        self.mode = "select"
                        self.selected = None
                        self.textbox.set_text("Choose your instrument...")

        return None

    # ------------------------------------------------
    # DRAW
    # ------------------------------------------------
    def draw(self, screen):
        screen.blit(self.background, (0, 0))
        self.textbox.draw(screen)

        # Instruments
        for data in self.instruments.values():
            img = data["hover_image"] if data["hover"] else data["image"]
            rect = img.get_rect(center=data["rect"].center)
            screen.blit(img, rect)

        # Confirmation buttons
        if self.mode == "confirm":
            pygame.draw.rect(screen, (180, 220, 180), self.accept_rect, border_radius=10)
            pygame.draw.rect(screen, (220, 180, 180), self.back_rect, border_radius=10)

            accept_text = self.font.render("Accept", True, (0, 0, 0))
            back_text   = self.font.render("Back",   True, (0, 0, 0))

            screen.blit(accept_text, accept_text.get_rect(center=self.accept_rect.center))
            screen.blit(back_text, back_text.get_rect(center=self.back_rect.center))
