# import necessary modules from each game file for dialogue management

from game import requirements as req
from lonely_bard_game.game.core import state
from lonely_bard_game.game.core.colors import COLORS
import random
import sys
import time
#-----------------------------Define Game Dialogue Text Speed by Player------------------------------------------------
#--Default text speed variable--
def setTextSpeed():
    #-- Allow player to set text speed preference --
    systemSays("Choose your preferred text speed:")
    systemSays("1) Slow")
    systemSays("2) Medium")
    systemSays("3) Fast")
    choice = input("> ")
    if choice == "1":
        state.textSpeed = 0.07
    elif choice == "2":
        state.textSpeed = 0.05
    elif choice == "3":
        state.textSpeed = 0.01
    else:
        #Invalid choice defaults to Medium
        systemSays("Invalid choice. Setting to default (Medium).")
        state.textSpeed = 0.05
    systemSays(f"Text speed set to {['Slow', 'Medium', 'Fast'][int(choice)-1] if choice in ['1','2','3'] else 'Medium'}.")
#---------------------------------Core Slow Print Function for dialogue----------------------------------------
def slowPrint(
    text,
    base_delay=None,
    jitter=0.01,
    pauses=None,
    color=None,
    end="\n"
):
    # Automatic text speed if not provided
    if base_delay is None:
        base_delay = state.textSpeed

    # Dynamic punctuation timing based on speed
    if pauses is None:
        if base_delay <= 0.02:  # FAST MODE
            pauses = {
                ".": 0.05,
                ",": 0.03,
                ";": 0.02,
                ":": 0.02,
                "!": 0.03,
                "?": 0.04,
                "…": 0.06,
            }
        else:  # SLOW + MEDIUM (original dramatic effect)
            pauses = {
                ".": 0.7,
                ",": 0.7,
                ";": 0.35,
                ":": 0.35,
                "!": 0.4,
                "?": 0.7,
                "…": 0.9,
            }

    # Apply color
    if color and color in COLORS:
        sys.stdout.write(COLORS[color])

    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()

        # Apply pause rules
        if char in pauses:
            time.sleep(pauses[char])

        # Base delay + jitter
        delay = base_delay + random.uniform(0, jitter)
        time.sleep(delay)

    # Reset color
    if color:
        sys.stdout.write(COLORS["reset"])

    sys.stdout.write(end)
    sys.stdout.flush()
#----------------------------Define text speed, jitter and color for narrations:-----------------------------------------------
#
# --Narrator--
def narratorSays(text):
    slowPrint(text, color="narrator")
# --Player--
def playerSays(text):
    slowPrint(text,base_delay=state.textSpeed, color="player")
# --NPCs--
def npcSays(text,base_delay=state.textSpeed, name=None):
    if name:
        slowPrint(f"{name}: {text}", base_delay=base_delay, color="npc")
    else:
        slowPrint(text, base_delay=base_delay, color="npc")
# --System Messages--
def systemSays(text):
    slowPrint(text, base_delay=0.02, jitter=0.0, color="system")
# --Important Messages--
def importantSays(text):
    slowPrint(text, base_delay=(state.textSpeed), jitter=0.01, color="important")
# --Continue Prompt--
def continuePrompt(prompt="\n[Press Enter to continue]"):
    systemSays(prompt)
    input()

#----------------------------Define Instrument Choice Dialogue---------------------------------------------------
def chooseInstrument():
    chooseInstrument = ["Lute", "Harp", "Flute", "Drum"]
    systemSays("What is beside you?:")
    systemSays("1) A Lute")
    systemSays("2) A Harp")
    systemSays("3) A Flute")
    systemSays("4) A Drum")
    choice = input("Choose an instrument: ")
    if choice == "1":
        state.selected_instrument = "Lute"
    elif choice == "2":
        state.selected_instrument = "Harp"
    elif choice == "3":
        state.selected_instrument = "Flute"
    elif choice == "4":
        state.selected_instrument = "Drum"
    else:
        systemSays("Invalid choice. Please select a valid instrument.")
        chooseInstrument()
#----------------------------Define player name input dialogue---------------------------------------------------
def playerName():
    playerSays("\nWhat is my name?... Do I even have one?")
    req.time.sleep(2)    
    playerName = input("Enter your name: ")
    state.playerName = playerName
    
    narratorSays("\nYou think to yourself")
    req.time.sleep(1)
    playerSays(f"\n{playerName}... Yes, that sounds right! I think I'm {playerName}...")
    req.time.sleep(1)
    narratorSays("\nYou feel a momentary wave of relief as you clutch onto this small fragment of identity you created.\nThough you know it feels wrong.")
    req.time.sleep(1)
    continuePrompt()
    return playerName
#----------------------------Define player plays instrument dialogue---------------------------------------------
#--Global variable to track if instrument has been played--
def playInstrument():
    state.instrumentPlayed

    systemSays(f"\nDo you wish to play your {state.selected_instrument} to try and soothe your mind?")
    systemSays("1) Yes")
    systemSays("2) No")
    choice = input("What is your choice: ")
    if choice == "1":
        narratorSays(f"You prepare to play your {state.selected_instrument} hoping to shake this unnerving feeling and find solace in its once familiar tune...")
        req.time.sleep(1)
        systemSays("Nothing happens")
        req.time.sleep(2)
        narratorSays("Your mind is drawing blanks on what to play")
        req.time.sleep(1)
        narratorSays("Melodies once familiar now lost within the fog that has blanketed your mind.")
        req.time.sleep(1)
        systemSays(f"You put your {state.selected_instrument} away")
        req.time.sleep(1)
        narratorSays("Maybe you'll remember later")
        req.time.sleep(2)
        narratorSays("Hopefully")
        req.time.sleep(2)
        continuePrompt()

        state.instrumentPlayed = True
    elif choice == "2":
        narratorSays(f"You decide against playing your {state.selected_instrument} for now, you do not wish to draw attention to yourself.")
        req.time.sleep(1)
        narratorSays("Maybe it's for the best, you can always try again later.")
        systemSays(f"You put your {state.selected_instrument} away")
        continuePrompt()

    else:
        systemSays("Invalid choice. Please select 1 or 2.")
        return playInstrument()
#----------------------------Define indecisive ending dialogue---------------------------------------------
def indecisiveEnding():
    state.playerMarked, state.instrumentPlayed, state.playerSpared, state.reflectedInPond

    gameoverEnding = ["1", "2", "3"]

    choice = random.choice(gameoverEnding)

    if choice == "1":
        narratorSays("\nUnable to decide, you remain still for a moment and soak in the sight of the strangely comforting yet frightening scenary of this land.")
        req.time.sleep(1)
        narratorSays("You decide to look up in an attempt to decipher the strange patterns in the every changing sky only to feel a dull ache begin to creep up your legs ")
        req.time.sleep(1)
        importantSays("As you look down to assess the growing pain you realize with horror that your once human legs have transformed into something unrecognizable.")
        req.time.sleep(1)
        importantSays("Panic sets in as you try to move but find yourself rooted to the ground, your lower half now a grotesque amalgamation of twisted roots and tendons.")
        req.time.sleep(1)
        importantSays("You become one with the land you so desperately wanted answers from.")
        req.time.sleep(1)
        importantSays("GAME OVER")

    elif choice == "2":
        narratorSays("\nDecision paralysis takes hold as you stand frozen, unable to choose a path.")
        req.time.sleep(1)
        narratorSays("Though you feel like you have an eternity to decide...the land decides for you.")
        narratorSays("...")
        narratorSays("You blink and suddenly find yourself surrounded by an eerie silence.")
        req.time.sleep(1)
        narratorSays("You finally feel like you're ready to decide, but as you muster up the courage to move, you realize there was nothing but a vast emptiness around you.")
        req.time.sleep(1)
        importantSays("The land had forgotten you and left you to your thoughts for 300 years")
        req.time.sleep(1)
        importantSays("Before you can even process what has happened, the last of your consciousness fades away.")
        req.time.sleep(1)
        importantSays("GAME OVER")
        
    elif choice == "3":
        narratorSays("You have toiled in this strange land for too long that you can't seem to decide for yourself.")
        req.time.sleep(1)
        importantSays("Feeling the weight of helplessness creep in, you succumb to the overwhelming despair.")
        req.time.sleep(1)
        importantSays("As if waiting for an invitation, the land and its grotesque creatures close in around you.")
        req.time.sleep(1)
        importantSays("You willingly give yourself to the land and its horrors, becoming one with the darkness.")
        req.time.sleep(1)
        importantSays("GAME OVER")
            
    response = input("Would you like to play again? (yes/no): ").lower()
    if response == "yes":
        return "restart"
    return "quit"
#----------------------------Define simple ending dialogue-------------------------------------------------
def simpleGameOver():
    importantSays("GAME OVER")
    choice = input("Would you like to play again? (yes/no): ").lower()
    if choice == "yes":
        return "restart"
    
    return "quit"
