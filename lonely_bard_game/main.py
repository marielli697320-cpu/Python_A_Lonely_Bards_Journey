# A small narrative game about a bard waking up alone in a strange place.
# Player choices affect the story's progression.
# Current scenes include title screen, waking up, choosing an instrument, and choosing to play it.
# Lots of room for expansion with more scenes and interactions.
# Created clear structure for scene management and transitions.
# Main game loop handles scene updates, drawing, and fade transitions.
# Structed for easy addition of new scenes and features.

import pygame

from game.core.display import init_display
from game.core.fade import FadeController

# Scene imports (ordered by story flow)
from game.scenes._00_titlescreen import TitleScreenScene
from game.scenes._01_wakeup import BeginScene
from game.scenes._02_instrument_choice import InstrumentChoiceScene
from game.scenes._03_playInstrument import PlayInstrumentScene
from game.scenes._04_playername import PlayerNameScene
from game.scenes._05_tobecontinued import ToBeContinuedScene


def runGame():
    # --------------------------------------------------
    # INITIALIZE
    # --------------------------------------------------
    pygame.init()
    screen = init_display()
    clock = pygame.time.Clock()

    # --------------------------------------------------
    # Fade controller (GLOBAL)
    # --------------------------------------------------
    fade = FadeController(screen)
    fade.start_fade_in()

    # --------------------------------------------------
    # Scene registry
    # --------------------------------------------------
    scenes = {
        "title": TitleScreenScene(screen),
        "begin": BeginScene(screen),
        "instrument_choice": InstrumentChoiceScene(screen),
        "play_instrument": PlayInstrumentScene(screen),
        "player_name": PlayerNameScene(screen),
        "to_be_continued": ToBeContinuedScene(screen),
    }

    current_scene = "title"
    scenes[current_scene].start()

    pending_scene = None
    running = True

    # --------------------------------------------------
    # MAIN LOOP
    # --------------------------------------------------
    while running:
        dt = clock.tick(60)
        events = pygame.event.get()
        mouse_pos = pygame.mouse.get_pos()

        # -------------------------------
        # Global quit
        # -------------------------------
        for event in events:
            if event.type == pygame.QUIT:
                running = False

        scene = scenes[current_scene]

        # -------------------------------
        # Scene update (only if not fading)
        # -------------------------------
        if not fade.active:
            next_scene = scene.update(events, mouse_pos, dt)

            if next_scene == "quit":
                running = False

            elif next_scene:
                pending_scene = next_scene
                fade.start_fade_out()

        # -------------------------------
        # Fade update (always)
        # -------------------------------
        fade.update(dt)

        # -------------------------------
        # Scene switch AFTER fade-out
        # -------------------------------
        if fade.done and pending_scene:
            current_scene = pending_scene
            scenes[current_scene].start()
            fade.start_fade_in()
            pending_scene = None

        # -------------------------------
        # DRAW
        # -------------------------------
        screen.fill((0, 0, 0))
        scene.draw(screen)
        fade.draw()
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    runGame()
