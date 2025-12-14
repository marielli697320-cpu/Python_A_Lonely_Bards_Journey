import pygame

class Scene:
    def __init__(self, background, hotspots):
        self.background = background
        self.hotspots = hotspots  # List of hotspot objects

    def draw(self, screen):
        screen.blit(self.background, (0,0))
        for h in self.hotspots:
            h.draw(screen)

    def update(self, events, mouse_pos):
        for h in self.hotspots:
            result = h.update(events, mouse_pos)
            if result is not None:
                return result  # e.g. return next scene name
        return None