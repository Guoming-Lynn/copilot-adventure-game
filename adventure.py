"""A small, branching command-line adventure."""

def choose(prompt, options):
    """Prompt until the player enters a valid option."""
    print(prompt)
    for key, text in options.items():
        print(f"  {key}. {text}")

    while True:
        choice = input("> ").strip().lower()
        if choice in options:
            return choice
        print("Please choose one of the listed options.")


def main():
    print("=== The Forgotten Lighthouse ===")
    print("A storm rolls over a dark, abandoned island.")
    print("The lighthouse is your only landmark.")

    choice = choose(
        "\nWhat do you do at the cliff?",
        {
            "1": "Climb down toward the beach",
            "2": "Follow the rocky path to the lighthouse",
            "3": "Search the nearby forest",
        },
    )

    if choice == "1":
        ending = beach_scene()
    elif choice == "2":
        ending = lighthouse_scene()
    else:
        ending = forest_scene()

    print("\n" + ending)
    print("Thanks for playing!")


def beach_scene():
    print("\nYou descend to the beach as waves crash on the rocks.")
    choice = choose(
        "A rowboat and a sealed cave are visible. Where do you go?",
        {
            "1": "Investigate the sealed cave",
            "2": "Take the rowboat",
        },
    )

    if choice == "1":
        choice = choose(
            "\nA sleeping sea serpent blocks the passage behind the cave.",
            {
                "1": "Sneak past it",
                "2": "Ring the bell hanging beside the entrance",
            },
        )
        if choice == "1":
            return "You return the lost lighthouse key to the keeper, and escape with the dawn."
        return "The serpent awakens peacefully and guides you to its treasure hoard."

    choice = choose(
        "\nThe storm tosses the small boat. A distant ship appears.",
        {
            "1": "Signal the ship",
            "2": "Head toward the lighthouse",
        },
    )
    if choice == "1":
        return "The ship rescues you, but the lighthouse's final secret remains undiscovered."
    return "The boat capsizes, but you awaken safely in the lighthouse keeper's dream."


def lighthouse_scene():
    print("\nThe lighthouse door stands open, creaking in the wind.")
    choice = choose(
        "Inside, you see stairs and a locked room.",
        {
            "1": "Climb the stairs",
            "2": "Try to open the locked room",
        },
    )

    if choice == "1":
        choice = choose(
            "\nAt the top, a shadow guards the ancient lantern.",
            {
                "1": "Light the lantern",
                "2": "Hide and wait",
            },
        )
        if choice == "1":
            return "The lantern shines across the sea, revealing a fleet and saving the island."
        return "The shadow notices you, but offers a warning instead of a fight."

    choice = choose(
        "\nThe key is hidden inside a dusty journal.",
        {
            "1": "Read the journal",
            "2": "Leave immediately",
        },
    )
    if choice == "1":
        return "The journal reveals that you are the lighthouse keeper's descendant."
    return "You flee during the storm and survive, though the island remains a mystery."


def forest_scene():
    print("\nTall trees block the moonlight. Something glimmers in the mud.")
    choice = choose(
        "You find a broken compass and a narrow trail.",
        {
            "1": "Follow the trail",
            "2": "Repair the compass",
        },
    )

    if choice == "1":
        choice = choose(
            "\nThe trail leads to a hidden village.",
            {
                "1": "Enter the village",
                "2": "Sneak around it",
            },
        )
        if choice == "1":
            return "The villagers welcome you as the one foretold in their old songs."
        return "You discover the villagers' secret meeting and become their unseen ally."

    choice = choose(
        "\nThe compass begins pointing straight down.",
        {
            "1": "Dig beneath the roots",
            "2": "Climb back to the cliff",
        },
    )
    if choice == "1":
        return "You uncover an ancient map leading to a forgotten kingdom."
    return "You escape the island and use the compass to help ships navigate forever."


if __name__ == "__main__":
    main()
