# Fade controller for fade in and fade out effects

import pygame

class FadeController:
    # -----------------------------
    # INITIALIZE
    # -----------------------------
    def __init__(self, screen):
        self.screen = screen
        self.surface = pygame.Surface(screen.get_size())
        self.surface.fill((0, 0, 0))

        self.active = False
        self.direction = None  # "in" or "out"
        self.alpha = 0
        self.speed = 300  # alpha per second
        self.done = False
    # Define start fade in settings
    def start_fade_in(self):
        self.active = True
        self.direction = "in"
        self.alpha = 255
        self.done = False
    # Define start fade out settings
    def start_fade_out(self):
        self.active = True
        self.direction = "out"
        self.alpha = 0
        self.done = False
    # -----------------------------
    # UPDATE
    # -----------------------------
    def update(self, dt):
        if not self.active:
            return

        delta = self.speed * dt / 1000
        # Update alpha based on direction
        if self.direction == "out":
            self.alpha += delta
            if self.alpha >= 255:
                self.alpha = 255
                self.active = False
                self.done = True
        # Update alpha based on direction
        elif self.direction == "in":
            self.alpha -= delta
            if self.alpha <= 0:
                self.alpha = 0
                self.active = False
                self.done = True
    # -----------------------------
    # DRAW
    # -----------------------------
    def draw(self):
        if self.alpha > 0:
            self.surface.set_alpha(int(self.alpha))
            self.screen.blit(self.surface, (0, 0))
