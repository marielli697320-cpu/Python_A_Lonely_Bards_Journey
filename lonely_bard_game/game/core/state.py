class GameState:
    def __init__(self):
        self.selected_instrument = None
        self.player_name = ""
        self.mode = "dialogue"   # "dialogue" | "input"
        self.cursor_timer = 0
        self.show_cursor = True


#global shared instance
state = GameState()

#-- Default text speed variable --
textSpeed = 0.03