import pygame
from game.ui.typing_text import TypingText
from game.core.colors import RGB_COLORS
from game.core.config import WIDTH, HEIGHT


class TextBox:
    #-------------------------------------------------
    # Initialize
    #-------------------------------------------------
    def __init__(
        # Initialize textbox with customizable appearance and behavior
        self,
        text="",
        speaker=None,
        height_ratio=0.25,
        padding=24,
        bg_color=(15, 10, 25),
        border_color=(180, 160, 220),
        border_radius=14,
        font_name="Georgia",
        font_size=28,
        text_speed=40,
    ):
        # Initialize namespace variables to be used
        self.width = WIDTH
        self.height = int(HEIGHT * height_ratio)
        self.x = 0
        self.y = HEIGHT - self.height

        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        # Padding and colors
        self.padding = padding
        self.bg_color = bg_color
        self.border_color = border_color
        self.border_radius = border_radius
        # Fonts
        self.font = pygame.font.SysFont(font_name, font_size)
        self.name_font = pygame.font.SysFont(font_name, 22, bold=True)
        # Speaker and text speed
        self.speaker = speaker
        self.text_speed = text_speed
        # Typing text handler
        self.typing = TypingText(
            text="",
            font=self.font,
            color=RGB_COLORS.get(speaker, (230, 230, 255)),
            speed=text_speed,
        )

        self.set_text(text, speaker)

    # -------------------------------------------------
    # Allow setting text with optional speaker and animation
    # -------------------------------------------------
    def set_text(self, text, speaker=None, animated=True):
        self.speaker = speaker
        color = RGB_COLORS.get(speaker, (230, 230, 255))
        self.typing.color = color
        # Wrap text to fit within textbox
        wrapped = self._wrap_text(text)
        self.typing.set_text(wrapped)
        # Immediately finish typing if not animated
        if not animated:
            self.typing.skip()

    def skip(self):
        self.typing.skip()
    # -------------------------------------------------
    # UPDATE
    # -------------------------------------------------
    def update(self, dt, events):
        self.typing.update(dt)
        # Check for user input to skip typing animation
        for event in events:
            if event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                if not self.typing.done:
                    self.typing.finish()   # complete sentence
                    return True            # signal "I handled typing"

        return False  # typing already done → scene may advance

    # -------------------------------------------------
    # DRAW
    # -------------------------------------------------
    def draw(self, screen):
        # Background
        pygame.draw.rect(
            screen,
            self.bg_color,
            self.rect,
            border_radius=self.border_radius,
        )
        # Border
        pygame.draw.rect(
            screen,
            self.border_color,
            self.rect,
            2,
            border_radius=self.border_radius,
        )

        # Speaker nameplate
        if self.speaker:
            self._draw_nameplate(screen)

        # Text drawing plus padding
        text_x = self.rect.x + self.padding
        text_y = self.rect.y + self.padding + (20 if self.speaker else 0)

        self.typing.draw(screen, text_x, text_y)


    # Wrap text to fit within textbox width
    def _wrap_text(self, text):
        words = text.split(" ")
        lines = []
        current_line = ""
        #Padding on both sides
        max_width = self.rect.width - self.padding * 2
        # Build lines word by word
        for word in words:
            test_line = current_line + word + " "
            if self.font.size(test_line)[0] <= max_width:
                current_line = test_line
            else:
                lines.append(current_line.rstrip())
                current_line = word + " "

        lines.append(current_line.rstrip())
        return "\n".join(lines)
    # Draw speaker nameplate with background, border, and text color
    def _draw_nameplate(self, screen):
        name_text = self.name_font.render(
            self.speaker.upper(),
            True,
            RGB_COLORS.get(self.speaker, (255, 255, 255)),
        )
        # Draw background rectangle and border
        plate_rect = name_text.get_rect()
        plate_rect.left = self.rect.left + self.padding
        plate_rect.bottom = self.rect.top - 6

        bg_rect = plate_rect.inflate(16, 8)
        # Draw background and border for nameplate
        pygame.draw.rect(
            screen,
            (40, 30, 70),
            bg_rect,
            border_radius=8,
        )
        # Draw border for nameplate
        pygame.draw.rect(
            screen,
            self.border_color,
            bg_rect,
            2,
            border_radius=8,
        )

        screen.blit(name_text, plate_rect)
