def run_igala_dictionary():
    # Initial English-to-Igala dictionary
    igala_dict = {
        "water": "omi",
        "food": "ujeñwu",
        "house": "unyi",
        "market": "aja",
        "dog": "abia",
        "greet": "gwa",
        "read": "gba",
        "run": "ra",
        "stop": "wee",
        "do": "che",
        "who": "ene",
        "you": "uwe",
        "well done": "agba / awa",
        "thank you": "agba / anago",
        "come": "lia",
        "go": "lo",
        "money": "okó",
        "child": "oma",
        "father": "attah",
        "mother": "iye"
    }

    print("=== Welcome to the Interactive Igala Dictionary ===")

    while True:
        print("\nChoose an option:")
        print("1. Translate an English word to Igala")
        print("2. Translate an Igala word to English")
        print("3. Add a new word to the dictionary")
        print("4. View all words in the dictionary")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            word = input("Enter the English word: ").strip().lower()
            translation = igala_dict.get(word)
            if translation:
                print(f"Igala translation for '{word}': {translation}")
            else:
                print(f"Sorry, '{word}' is not in the dictionary yet.")

        elif choice == "2":
            igala_word = input("Enter the Igala word: ").strip().lower()
            found = [eng for eng, ig in igala_dict.items() if igala_word in ig.lower()]
            if found:
                print(f"English translation for '{igala_word}': {', '.join(found)}")
            else:
                print(f"Sorry, '{igala_word}' was not found.")

        elif choice == "3":
            eng_word = input("Enter the English word: ").strip().lower()
            igala_word = input("Enter its Igala translation: ").strip().lower()
            igala_dict[eng_word] = igala_word
            print(f"Added: '{eng_word}' -> '{igala_word}'")

        elif choice == "4":
            print("\n--- Dictionary Entries ---")
            for eng, ig in sorted(igala_dict.items()):
                print(f"{eng.capitalize()} : {ig}")

        elif choice == "5":
            print("Ódà! (Goodbye!)")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    run_igala_dictionary()
