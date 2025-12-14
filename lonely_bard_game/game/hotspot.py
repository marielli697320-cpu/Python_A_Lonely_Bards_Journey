import pygame

class Hotspot:
    def __init__(self, rect, hover_text=None, on_click=None):
        self.rect = pygame.Rect(rect)
        self.hover_text = hover_text
        self.on_click = on_click
        self.show_tooltip = False

    def update(self, events, mouse_pos):
        self.show_tooltip = self.rect.collidepoint(mouse_pos)

        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.show_tooltip and self.on_click:
                    return self.on_click()  # return scene ID
        return None

    def draw(self, screen):
        if self.show_tooltip and self.hover_text:
            font = pygame.font.SysFont("Arial", 24)
            surf = font.render(self.hover_text, True, (255,255,255))
            screen.blit(surf, (self.rect.x, self.rect.y - 30))