
import pygame
from game.core.config import WIDTH, HEIGHT
import os

GAME_ROOT = os.path.dirname(
    os.path.dirname(__file__)  # goes from core/ → game/
)

ASSET_PATH = os.path.join(GAME_ROOT, "Assets", "images")

# ------------------------------------------
# Initialize Display Window
# ------------------------------------------
def init_display():
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("A Lonely Bard's Journey")
    return screen

# ------------------------------------------
# Asset Loading Helper
# ------------------------------------------

def load_image(filename, scale_to=None):
    full_path = os.path.join(ASSET_PATH, filename)

    if not os.path.exists(full_path):
        raise FileNotFoundError(f"[IMAGE ERROR] Cannot find: {full_path}")

    image = pygame.image.load(full_path).convert_alpha()

    if scale_to:
        image = pygame.transform.scale(image, scale_to)

    return image

# ------------------------------------------
# Utility: Scale any image to screen width
# ------------------------------------------
def scale_to_screen(img):
    """Scales an image proportionally to fit WIDTH x HEIGHT."""
    return pygame.transform.scale(img, (WIDTH, HEIGHT))
