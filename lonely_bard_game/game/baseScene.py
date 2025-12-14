#A structured base scene class for game scenes to inherit from

class BaseScene:
    """
    Base class for all scenes.
    Every scene in the game MUST inherit from this.
    """

    def __init__(self, screen):
        self.screen = screen
        self.finished = False   # Optional: use if needed
        self.next_scene = None # Scene transition signal

    # -------------------------------------------------
    # Called ONCE when the scene becomes active
    # -------------------------------------------------
    def start(self):
        """
        Reset scene-specific state here.
        Override in child classes.
        """
        pass

    # -------------------------------------------------
    # Called EVERY FRAME
    # events    → pygame event list
    # mouse_pos → pygame.mouse.get_pos()
    # dt        → milliseconds since last frame
    # -------------------------------------------------
    def update(self, events, mouse_pos, dt):
        """
        Handle input & logic.
        Return a string scene name to transition.
        """
        return None

    # -------------------------------------------------
    # Called EVERY FRAME (after update)
    # -------------------------------------------------
    def draw(self, screen):
        """
        Draw everything to the screen.
        """
        pass
