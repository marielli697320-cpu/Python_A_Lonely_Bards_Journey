import pygame
from game.core.display import load_image, WIDTH, HEIGHT
from game.ui.textbox import TextBox
from game.core.state import state


class BeginScene:
    # ------------------------------------------------
    # INITIALIZE
    # ------------------------------------------------
    def __init__(self, screen):
        self.screen = screen
        # Load background image
        self.bg_intro = load_image("begin1.png", scale_to=(WIDTH, HEIGHT))
        self.bg_after_instrument = load_image("begin1.png", scale_to=(WIDTH, HEIGHT))
        self.background = self.bg_intro
        self.textbox = TextBox(height_ratio=0.25)
        self.finished = False
        self.did_fade_in = False

    # ---------------------------------------------------------
    # Starting behavior
    # ---------------------------------------------------------
    def start(self):
    # If instrument already chosen, switch background
        if state.selected_instrument is not None:
            self.background = self.bg_after_instrument
        else:
            self.background = self.bg_intro

        # Building fresh dialogue list
        self.dialogue = [
            "You awaken in a strange but nostalgic land. The skies above swirl with an unnatural pattern as the colors meld into something you can barely describe.",
            "Your mind is in disarray, but you feel an all too familiar object by your side—an instrument you once cherished."
        ]
        self.textbox = TextBox(height_ratio=0.25)
        self.dialogue_index = 0
        self.finished = False  # when true → move to next scene
        self.textbox.set_text(self.dialogue[0],
        speaker = "narrator"
        )
    # Display current dialogue in the textbox
    def show_current_line(self):
        if self.dialogue_index < len(self.dialogue):
            self.textbox.set_text(self.dialogue[self.dialogue_index])
        else:
            self.finished = True

    # ---------------------------------------------------------
    # UPDATE
    # --------------------------------------------------------- 
    def update(self, events, mouse_pos, dt):
        # Update textbox and check if it consumed input
        consumed = self.textbox.update(dt, events)
        # Scene does not advance if textbox consumed input
        if consumed:
            return None
        # -- Dialogue Mode --
        advance = False
        for event in events:
            if event.type == pygame.KEYDOWN and event.key in (
                pygame.K_z, pygame.K_SPACE, pygame.K_RETURN
            ):
                advance = True
            if event.type == pygame.MOUSEBUTTONDOWN:
                advance = True
        # Advance dialogue until finished then move to next scene
        if advance and self.textbox.typing.done:
            self.dialogue_index += 1

            if self.dialogue_index < len(self.dialogue):
                self.textbox.set_text(
                    self.dialogue[self.dialogue_index],
                    speaker="narrator"
                )
            else:
                return "instrument_choice"

        return None

    # ---------------------------------------------------------
    # DRAW
    # ---------------------------------------------------------
    def draw(self, screen):
        screen.blit(self.background, (0, 0))
        self.textbox.draw(screen)



