import random
from datetime import datetime

# -----------------------------
# GLOBAL VARIABLES
# -----------------------------
inventory = []
health = 5


# -----------------------------
# MENU SYSTEM
# -----------------------------
def menu():
    print("\n=== PARANORMAL CLUB ===")
    print("1. Start Game")
    print("2. Instructions")
    print("3. Quit")
    choice = input("> ")

    while choice not in ["1", "2", "3"]:
        choice = input("Pick 1, 2, or 3: ")

    return choice


def instructions():
    print("\n==== INSTRUCTIONS ====")
    print("You explore a haunted school building.")
    print("Make choices carefully, collect items, and survive the events.")
    print("Your ending will be saved to a text file.")
    input("\nPress ENTER to go back to the menu.")


# -----------------------------
# FUNCTION WITH PARAMETERS
# -----------------------------
def move_player(steps, health_value):
    """Moves the player and reduces health based on steps."""
    print(f"\nYou walk {steps} steps down the hallway...")
    health_value -= 1
    print("Health:", health_value)
    return health_value


# -----------------------------
# RANDOM EVENT SYSTEM
# -----------------------------
def random_event():
    global health
    events = ["cold breeze", "weird shadow", "nothing"]
    event = random.choice(events)

    print("\nA random event happens:", event)

    if event == "cold breeze":
        health -= 1
        print("A cold wind chills you. -1 health.")
    elif event == "weird shadow":
        inventory.append("strange note")
        print("A shadow drops a strange note. (+1 item)")


# -----------------------------
# SAVE GAME FUNCTION
# -----------------------------
def save_game(player_name, ending):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("paranormal_save.txt", "a") as file:
        file.write("\n===== PARANORMAL CLUB SAVE =====\n")
        file.write(f"Player: {player_name}\n")
        file.write(f"Final Health: {health}\n")
        file.write(f"Inventory: {inventory}\n")
        file.write(f"Ending: {ending}\n")
        file.write(f"Time: {timestamp}\n")
        file.write("================================\n")

    print("\nYour ending has been saved to paranormal_save.txt")


# -----------------------------
# MAIN GAME / SCENE FUNCTION
# -----------------------------
def start_game():
    global health, inventory

    # Reset each playthrough
    health = 5
    inventory = []

    player_name = input("\nEnter your name: ")
    print(f"\nWelcome, {player_name}. You join the paranormal club.")
    print("Your team enters an old haunted classroom...")

    playing = True

    while playing:

        print("\nWhere do you want to go?")
        print("A: Check the desk")
        print("B: Inspect the closet")
        print("C: Leave the room")

        choice = input("> ").lower()
        while choice not in ["a", "b", "c"]:
            choice = input("Pick A, B, or C: ").lower()

        # -------------------------
        # ENDING — CHICKEN / UNAWARE
        # -------------------------
        if choice == "c":
            print("\nYou leave without investigating.")
            print("You never learn the truth... the dream continues.")
            ending = "Unaware"
            save_game(player_name, ending)
            return

        # -------------------------
        # DESK PATH
        # -------------------------
        if choice == "a":
            health = move_player(5, health)
            random_event()

            if health <= 0:
                print("\nYou collapse as the dream breaks apart...")
                print("ENDING: Lost")
                save_game(player_name, "Lost")
                return

            print("\nA glowing riddle appears on the desk:")
            answer = input("What has keys but can't open doors? ").lower()

            if answer == "piano":
                print("\nThe room warps and dissolves...")
                print("You realize this world is only a dream.")
                print("ENDING: Dream Awakened")
                save_game(player_name, "Dream Awakened")
                return
            else:
                print("\nWrong. The message burns away. You feel dizzy. -1 health")
                health -= 1

                if health <= 0:
                    print("\nYou collapse as the dream breaks apart...")
                    print("ENDING: Lost")
                    save_game(player_name, "Lost")
                    return

        # -------------------------
        # CLOSET PATH — THIRD ENDING
        # -------------------------
        if choice == "b":
            print("\nYou open the closet slowly...")
            random_event()

            if "strange note" in inventory:
                print("\nThe note glows inside your pocket...")
                print("A spirit forms and guides you safely out.")
                print("ENDING: Spirit Guided")
                save_game(player_name, "Spirit Guided")
                return
            else:
                print("\nA loud scream fills the closet.")
                health -= 2
                print("You lose 2 health. Current:", health)

                if health <= 0:
                    print("\nThe darkness swallows you.")
                    print("ENDING: Lost")
                    save_game(player_name, "Lost")
                    return

                print("\nYou run out of the room in terror.")
                print("ENDING: Terrified Escape")
                save_game(player_name, "Terrified Escape")
                return


# -----------------------------
# MAIN MENU LOOP
# -----------------------------
running = True
while running:
    choice = menu()

    if choice == "1":
        start_game()
    elif choice == "2":
        instructions()
    else:
        print("\nGoodbye!")
        running = False
