import random
import pygame

class TypingText:
    # -----------------------------
    # INITIALIZE
    # ----------------------------
    def __init__(
        self,
        text,
        font,
        color=(255, 255, 255),
        speed=40,     # ms per character
        pauses=None,
        jitter=10
    ):
        self.font = font
        self.color = color
        self.speed = speed
        self.jitter = jitter
        # Define pauses for punctuation, add dramatic effect
        self.pauses = pauses or {
            ".": 400,
            ",": 200,
            "!": 300,
            "?": 350,
            "…": 600,
        }

        self.set_text(text)

    # Define text to display
    def set_text(self, text):
        self.full_text = text
        self.visible_text = ""
        self.index = 0
        self.timer = 0
        self.done = False

    def finish(self):
        # Complete the text immediately
        self.visible_text = self.full_text
        self.char_index = len(self.full_text)
        self.done = True

    # -----------------------------
    # UPDATE
    # -----------------------------
    def update(self, dt):
        # Update typing animation based on elapsed time
        if self.done:
            return

        self.timer += dt
        chars_to_add = int(self.timer * self.speed / 1000)
        
        if chars_to_add > 0:
            self.timer = 0
            self.index += chars_to_add
            self.visible_text = self.full_text[:self.index]
        
            if self.index >= len(self.full_text):
                self.visible_text = self.full_text
                self.done = True



    # Define skip behavior when user wants to fast-forward
    def skip(self):
        self.visible_text = self.full_text
        self.done = True
    # -----------------------------
    # Draw text
    # -----------------------------
    def draw(self, surface, x, y):
        text_surface = self.font.render(self.visible_text, True, self.color)
        surface.blit(text_surface, (x, y))
