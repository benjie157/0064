ijaw_dictionary = {
    "nua": {
        "meaning": "Thank you / Welcome / Well done (widely used in Kolokuma and central Izon)",
        "pronunciation": "NOO-ah",
        "example": "Nua, ini bara! (Thank you very much!)",
    },
    "seridou": {
        "meaning": "Good morning (Also spelled 'Seridei' in some clans)",
        "pronunciation": "seh-ree-DOH",
        "example": "Seridou! Tubara? (Good morning! How are you?)",
    },
    "tubara": {
        "meaning": "How are you? (Also spelled 'Tebra')",
        "pronunciation": "too-BAH-rah",
        "example": "Tubara? Emi. (How are you? I am fine.)",
    },
    "beni": {
        "meaning": "Water",
        "pronunciation": "BEH-nee",
        "example": "Beni piri mi. (Give me water.)",
    },
    "fiyai": {
        "meaning": "Food",
        "pronunciation": "fee-YAI",
        "example": "Fiyai bo fi. (Come and eat food.)",
    },
    "wari": {
        "meaning": "House / Home",
        "pronunciation": "WAH-ree",
        "example": "A mu wari. (I am going home.)",
    },
    "bo": {
        "meaning": "Come",
        "pronunciation": "BOH",
        "example": "Bo be! (Come here!)",
    },
    "mu": {
        "meaning": "Go",
        "pronunciation": "MOO",
        "example": "Di mu. (Goodbye / Go well.)",
    },
    "egberi": {
        "meaning": "Word / News / Story",
        "pronunciation": "eh-GBEH-ree",
        "example": "Egberi fa! (No problem / There is no bad news!)",
    },
}


def start_ijaw_dictionary():
    print("=== Nua! (Welcome to the Ijaw / Izon Learner's Dictionary) ===")
    print("Type an Ijaw word to understand it, or type 'list' to see available words.")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("Enter an Ijaw word: ").strip().lower()

        if user_input == "exit":
            print("Di mu! (Goodbye / Go well!)")
            break

        elif user_input == "list":
            print("\nAvailable Ijaw words:", ", ".join(ijaw_dictionary.keys()), "\n")

        elif user_input in ijaw_dictionary:
            word_info = ijaw_dictionary[user_input]
            print(f"\n--- {user_input.capitalize()} ---")
            print(f"Meaning:       {word_info['meaning']}")
            print(f"Pronunciation: {word_info['pronunciation']}")
            print(f"Example:       {word_info['example']}\n")

        else:
            print(f"\nSorry, '{user_input}' is not in the dictionary yet.")
            add_choice = input("Would you like to add it? (yes/no): ").strip().lower()
            if add_choice == "yes":
                meaning = input("Enter the English meaning: ").strip()
                pronunciation = input("Enter how it is pronounced: ").strip()
                example = input("Enter an example sentence: ").strip()

                ijaw_dictionary[user_input] = {
                    "meaning": meaning,
                    "pronunciation": pronunciation,
                    "example": example,
                }
                print(f"'{user_input}' has been added to your dictionary!\n")
            else:
                print()


# Run the program
if __name__ == "__main__":
    start_ijaw_dictionary()