def run_igala_dictionary():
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
        "mother": "iye",
    }

    print("=== Welcome to the Interactive Igala Dictionary ===")

    while True:
        print("\nChoose an option:")
        print("1. Translate English to Igala")
        print("2. Translate Igala to English")
        print("3. Add a new word")
        print("4. View all words")
        print("5. Drop (Delete) a word")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

    
        if choice == "1":
            word = input("Enter the English word: ").strip().lower()
            if word in igala_dict:
                print(f"Igala: {igala_dict[word]}")
            else:
                print(f"Sorry, '{word}' is not in the dictionary.")

       
        elif choice == "2":
            igala_word = input("Enter the Igala word: ").strip().lower()
            matches = []

            for eng, ig in igala_dict.items():
                if igala_word in ig.lower():
                    matches.append(eng)

            if matches:
                print(f"English: {', '.join(matches)}")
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
            print("\n--- Drop a Word ---")
            word = input("Enter the English word you want to delete: ").strip().lower()

            if word in igala_dict:
                confirm = input(f"Delete '{word}' ({igala_dict[word]})? (yes/no): ").strip().lower()
                if confirm == "yes":
                    del igala_dict[word]
                    print(f"'{word}' has been removed.")
                else:
                    print("Cancelled.")
            else:
                print(f"'{word}' was not found in the dictionary.")

      
        elif choice == "6":
            print("Ódà! (Goodbye!)")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    run_igala_dictionary()