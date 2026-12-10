def ask_choice(prompt, choices):
    """Ask until the player enters one of the listed choices."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in choices:
            return answer
        print(f"Please choose {', '.join(choices)}.")


def play_game():
    print("\nYou find a map leading to a hidden mountain treasure.")
    path = ask_choice(
        "Do you take the forest trail (1) or enter the cave (2)? ",
        ("1", "2"),
    )
    choices_made = 1

    if path == "1":
        print("\nThe forest trail splits at a rushing river.")
        choice = ask_choice(
            "Cross the old bridge (1) or visit a nearby cabin (2)? ",
            ("1", "2"),
        )
        choices_made += 1
        if choice == "1":
            print("\nThe bridge holds! You reach the mountain and find the treasure. You win!")
        else:
            print("\nThe cabin belongs to a friendly guide who shows you a safe route home. The adventure ends safely.")
    else:
        print("\nInside the cave, you hear water echoing in the dark.")
        choice = ask_choice(
            "Follow the glowing crystals (1) or walk beside the stream (2)? ",
            ("1", "2"),
        )
        choices_made += 1
        if choice == "1":
            print("\nThe crystals light the way to a chest of treasure. You win!")
        else:
            print("\nThe stream leads you to an underground lake, where a boat carries you back outside. The adventure ends safely.")

    print(f"You made {choices_made} choices during this playthrough.")


def main():
    while True:
        play_game()
        replay = ask_choice("\nWould you like to play again? (y/n) ", ("y", "n"))
        if replay == "n":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
