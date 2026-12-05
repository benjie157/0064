hausa_dictionary = {
    "sannu": {
        "meaning": "Hello / Sorry",
        "pronunciation": "SAHN-noo",
        "example": "Sannu da zuwa! (Welcome!)",
    },
    "nagode": {
        "meaning": "Thank you",
        "pronunciation": "nah-GOH-deh",
        "example": "Nagode sosai. (Thank you very much.)",
    },
    "ina kwana": {
        "meaning": "Good morning",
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
  print("=== Barka da zuwa! (Hausa Learner's Dictionary) ===")

  while True:
    print(
        "\nMenu: [1] Search  [2] List Words  [3] Add Word  [4] Drop Word  [5]"
        " Exit"
    )
    choice = input("Choose an option (1-5): ").strip()

 
    if choice == "1":
      word = input("Enter a Hausa word: ").strip().lower()
      if word in hausa_dictionary:
        info = hausa_dictionary[word]
        print(f"\n--- {word.capitalize()} ---")
        print(f"Meaning: {info['meaning']}")
        print(f"Pronunciation: {info['pronunciation']}")
        print(f"Example: {info['example']}")
      else:
        print(f"Sorry, '{word}' is not in the dictionary.")

   
    elif choice == "2":
      print("\nAvailable words:", ", ".join(hausa_dictionary.keys()))

 
    elif choice == "3":
      word = input("Enter the new Hausa word: ").strip().lower()
      if word in hausa_dictionary:
        print(f"'{word}' is already in the dictionary.")
      else:
        meaning = input("Enter English meaning: ").strip()
        pronunciation = input("Enter pronunciation: ").strip()
        example = input("Enter an example sentence: ").strip()
        hausa_dictionary[word] = {
            "meaning": meaning,
            "pronunciation": pronunciation,
            "example": example,
        }
        print(f"'{word}' has been added!")


    elif choice == "4":
      print("\n--- Drop a Word ---")
      print("Current words:", ", ".join(hausa_dictionary.keys()))
      word = input("Enter the Hausa word to delete: ").strip().lower()

      if word in hausa_dictionary:
        confirm = (
            input(f"Are you sure you want to drop '{word}'? (yes/no): ")
            .strip()
            .lower()
        )
        if confirm == "yes":
          del hausa_dictionary[word]
          print(f"'{word}' has been dropped from the dictionary.")
        else:
          print("Cancelled.")
      else:
        print(f"'{word}' was not found.")

  
    elif choice == "5":
      print("Sai an jima! (Goodbye!)")
      break

    else:
      print("Invalid option. Please choose 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
  start_dictionary()