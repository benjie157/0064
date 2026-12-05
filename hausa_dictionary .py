=hausa_dictionary = {
    "sannu": {
        "meaning": "Hello / Sorry (used as a general greeting or expression of sympathy)",
        "pronunciation": "SAHN-noo",
        "example": "Sannu da zuwa! (Welcome! / Hello on your arrival!)",
    },
    "nagode": {
        "meaning": "Thank you",
        "pronunciation": "nah-GOH-deh",
        "example": "Nagode sosai. (Thank you very much.)",
    },
    "ina kwana": {
        "meaning": "Good morning (Literally: How did you sleep?)",
        "pronunciation": "ee-NAH KWAH-nah",
        "example": "Ina kwana? Lafiya lau. (Good morning? Very well.)",
    },
    "ruwa": {
        "meaning": "Water",
        "pronunciation": "ROO-wah",
        "example": "Ina son shan ruwa. (I want to drink water.)",
    },
    "abinci": {
        "meaning": "Food",
        "pronunciation": "ah-BIN-chee",
        "example": "Abinci yana da dadi. (The food is delicious.)",
    },
    "gida": {
        "meaning": "House / Home",
        "pronunciation": "GEE-dah",
        "example": "Zan tafi gida yanzu. (I will go home now.)",
    },
    "lafiya": {
        "meaning": "Health / Fine / Peace",
        "pronunciation": "LAH-fee-yah",
        "example": "Kana lafiya? (Are you fine?)",
    },
}


def start_dictionary():
    print("=== Barka da zuwa! (Welcome to the Hausa Learner's Dictionary) ===")
    print("Type a Hausa word to understand it, or type 'list' to see available words.")
    print("Type 'exit' to quit.\n")

    while True:
        # Get input from the user and convert to lowercase to avoid case-sensitivity issues
        user_input = input("Enter a Hausa word: ").strip().lower()

        if user_input == "exit":
            print("Sai an jima! (Goodbye / See you later!)")
            break

        elif user_input == "list":
            print("\nAvailable Hausa words:", ", ".join(hausa_dictionary.keys()), "\n")

        elif user_input in hausa_dictionary:
            word_info = hausa_dictionary[user_input]
            print(f"\n--- {user_input.capitalize()} ---")
            print(f"Meaning:       {word_info['meaning']}")
            print(f"Pronunciation: {word_info['pronunciation']}")
            print(f"Example:       {word_info['example']}\n")

        else:
            print(f"\nSorry, '{user_input}' is not in the dictionary yet.")
            # Offer the user the chance to teach the program a new word
            add_choice = input("Would you like to add it? (yes/no): ").strip().lower()
            if add_choice == "yes":
                meaning = input("Enter the English meaning: ").strip()
                pronunciation = input("Enter how it is pronounced: ").strip()
                example = input("Enter an example sentence: ").strip()

                hausa_dictionary[user_input] = {
                    "meaning": meaning,
                    "pronunciation": pronunciation,
                    "example": example,
                }
                print(f"'{user_input}' has been added to your dictionary!\n")
            else:
                print()
                



if __name__ == "__main__":
    start_dictionary()