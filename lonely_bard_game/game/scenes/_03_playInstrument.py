import pygame
from game.core.display import load_image, WIDTH, HEIGHT
from game.ui.textbox import TextBox
from game.core.state import state

# Define mapping of instrument names to image filenames
instrumentsImages = {
    "Drums": "drums.png",
    "Lute": "lute.png",
    "Flute": "flute.png",
    "Lyre": "lyre.png",
    "instrument": "instrument_generic.png"
}

# Create play instrument scene
class PlayInstrumentScene:
    # -----------------------------
    # INITIALIZE
    # -----------------------------
    def __init__(self, screen):
        # Define initial variables and load assets
        self.screen = screen
        self.bg_play_instrument = load_image("playinstrument.png", scale_to=(WIDTH, HEIGHT))
        self.background = self.bg_play_instrument
        self.instrument_image = None
        
        #Font for buttons and text
        self.font = pygame.font.SysFont("Georgia", 32)
        self.textbox = TextBox("",height_ratio=0.25)
        self.dialogue_index = 0
        self.finished = False  # when true → move to next scene
        self.mode = "dialogue"

        textbox_height = int(HEIGHT * 0.25)
        textbox_top = HEIGHT - textbox_height

        button_y = textbox_top - 80  # 80px above textbox

        self.play_rect = pygame.Rect(WIDTH//2 - 220, button_y, 200, 50)
        self.avoid_rect = pygame.Rect(WIDTH//2 + 20,  button_y, 200, 50)

    # ---------------------------------------------------------
    # Starting behavior
    # ---------------------------------------------------------
    def start(self):
        instrument = state.selected_instrument if state.selected_instrument else "instrument"
        # Load appropriate instrument image
        instrument_img = load_image(f"{state.selected_instrument.lower()}.png")
        # Scale instrument image for display
        instrument_img = pygame.transform.scale(instrument_img, (500, 500))

        instrument_rect = instrument_img.get_rect(center=(WIDTH//2, HEIGHT//2 - 40))
        self.screen.blit(instrument_img, instrument_rect)
        self.instrument_image = instrument_img
        self.instrument_rect = instrument_rect

        self.dialogue_index = 0
        self.mode = "dialogue"

        # Index for dialogue lines
        self.dialogue = [f"Your {instrument}. Somehow the sight of it alone makes your stomach churn as you feel your face distort with grief.",
                         "...",
                         "Grief?",
                         f"You can't quite understand why your body reacted with such disdain just now. Maybe trying out your {instrument} will ease your mind."
        ]
        # Branching dialogue based on player choice
        self.dialogue_avoid = [f"You decide against playing your {instrument} for now, you do not wish to draw attention to yourself.",
                         "Maybe it's for the best, you can always try again later.",
                         f"You put your {instrument} away."
        ]
        self.dialogue_play = [f"You prepare to play your {instrument} hoping to shake this unnerving feeling and find solace in its once familiar tune..",
                                "...",
                                "Nothing happens.",
                                "Your mind is drawing blanks on what to play",
                                "Melodies once familiar now lost within the fog that has blanketed your mind.",
                                f"You put your {instrument} away",
                                "Maybe you'll remember later",
                                "...",
                                "Hopefully."
        
        ]
        self.textbox.set_text(self.dialogue[0])
    # ---------------------------------------------------------
    # UPDATE
    # --------------------------------------------------------- 
    def update(self, events, mouse_pos, dt):
        # Let textbox handle typing / skip
        consumed = self.textbox.update(dt, events)
        if consumed:
            return None
        # -- Choice Mode --
        if self.mode == "choice":
            for event in events:
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

                    if self.play_rect.collidepoint(mouse_pos):
                        state.instrument_played = True
                        self.dialogue = self.dialogue_play
                        self.dialogue_index = 0
                        self.mode = "dialogue"
                        self.textbox.set_text(self.dialogue[0])
                        return None

                    elif self.avoid_rect.collidepoint(mouse_pos):
                        state.instrument_played = False
                        self.dialogue = self.dialogue_avoid
                        self.dialogue_index = 0
                        self.mode = "dialogue"
                        self.textbox.set_text(self.dialogue[0])
                        return None

        # -- Dialogue Mode --
        elif self.mode == "dialogue":
            for event in events:
                if event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):

                    # First click finishes typing
                    if not self.textbox.typing.done:
                        self.textbox.skip()
                        return None

                    # Advance dialogue
                    self.dialogue_index += 1

                    # Still dialogue left
                    if self.dialogue_index < len(self.dialogue):
                        self.textbox.set_text(self.dialogue[self.dialogue_index])
                        return None

                    # Dialogue finished enter choice mode
                    if self.dialogue is not self.dialogue_play and self.dialogue is not self.dialogue_avoid:
                        self.mode = "choice"
                        self.textbox.set_text("Will you play your instrument or avoid it?")
                        return None

                    # Play/Avoid dialogue finished move to next scene
                    return "to_be_continued"
        return None
    
    # -------------------------
    # DRAW
    # -------------------------
    def draw(self, screen):
        # Background
        screen.blit(self.background, (0, 0))

        # Instrument image (centered in hands)
        if self.instrument_image:
            screen.blit(self.instrument_image, self.instrument_rect)

        # Choice buttons
        if self.mode == "choice":
            pygame.draw.rect(screen, (180, 220, 180), self.play_rect, border_radius=10)
            pygame.draw.rect(screen, (200, 200, 200), self.avoid_rect, border_radius=10)

            play_text  = self.font.render("Play", True, (0, 0, 0))
            avoid_text = self.font.render("Avoid", True, (0, 0, 0))

            screen.blit(
                play_text,
                play_text.get_rect(center=self.play_rect.center)
            )
            screen.blit(
                avoid_text,
                avoid_text.get_rect(center=self.avoid_rect.center)
            )

        # Textbox always last (foreground)
        self.textbox.draw(screen)





