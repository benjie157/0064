ijaw_dictionary = {
    "nua": {
        "meaning": "Thank you / Welcome / Well done",
        "pronunciation": "NOO-ah",
        "example": "Nua, ini bara! (Thank you very much!)",
    },
    "seridou": {
        "meaning": "Good morning (Also spelled 'Seridei')",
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

    while True:
        # DROP-DOWN STYLE MENU
        print("\n-------------------------")
        print("       MAIN MENU")
        print("-------------------------")
        print("1. Search for a word")
        print("2. List all words")
        print("3. Add a new word")
        print("4. Drop (Delete) a word")
        print("5. Exit")
        print("-------------------------")

        choice = input("Select an option (1-5): ").strip()

        
        if choice == "1":
            word = input("Enter an Ijaw word: ").strip().lower()
            if word in ijaw_dictionary:
                info = ijaw_dictionary[word]
                print(f"\n--- {word.capitalize()} ---")
                print(f"Meaning:       {info['meaning']}")
                print(f"Pronunciation: {info['pronunciation']}")
                print(f"Example:       {info['example']}")
            else:
                print(f"Sorry, '{word}' is not in the dictionary.")

        
        elif choice == "2":
            print("\nAvailable Ijaw words:")
            for word in sorted(ijaw_dictionary.keys()):
                print(f"- {word.capitalize()}")

       
        elif choice == "3":
            word = input("Enter the new Ijaw word: ").strip().lower()
            if word in ijaw_dictionary:
                print(f"'{word}' is already in the dictionary.")
            else:
                meaning = input("Enter the English meaning: ").strip()
                pronunciation = input("Enter how it is pronounced: ").strip()
                example = input("Enter an example sentence: ").strip()

                ijaw_dictionary[word] = {
                    "meaning": meaning,
                    "pronunciation": pronunciation,
                    "example": example,
                }
                print(f"'{word}' has been added!")

        
        elif choice == "4":
            print("\nAvailable words:", ", ".join(ijaw_dictionary.keys()))
            word = input("Enter the Ijaw word to drop: ").strip().lower()

            if word in ijaw_dictionary:
                confirm = input(f"Are you sure you want to delete '{word}'? (yes/no): ").strip().lower()
                if confirm == "yes":
                    del ijaw_dictionary[word]
                    print(f"'{word}' has been removed.")
                else:
                    print("Cancelled.")
            else:
                print(f"'{word}' was not found.")

       
        elif choice == "5":
            print("Di mu! (Goodbye / Go well!)")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    start_ijaw_dictionary()