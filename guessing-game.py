#Ridley O. Angeles
#BSIT 3A

import random

def guessing_game():
    print("=== Welcome to the Guessing Game! ===")

    # Difficulty Levels (Optional)
    print("\nChoose Difficulty Level:")
    print("1. Easy (1 - 10)")
    print("2. Medium (1 - 20)")
    print("3. Hard (1 - 50)")

    choice = input("Enter 1, 2, or 3: ")

    if choice == "1":
        max_num = 10
    elif choice == "2":
        max_num = 20
    elif choice == "3":
        max_num = 50
    else:
        print("Invalid choice. Defaulting to Medium (1-20).")
        max_num = 20

    secret_number = random.randint(1, max_num)
    score = 100  
    attempts = 0

    while True: 
        try:
            guess = int(input(f"\nGuess a number between 1 and {max_num}: "))
            attempts += 1
            score -= 5  

            if guess == secret_number:
                print("You guessed the correct number!")
                print(f"Attempts: {attempts}")
                print(f"Final Score: {score}")
                break
            else:
                print("Sorry, you guessed the wrong number. Please try again!")
        except ValueError:
            print(" Please enter a valid number!")

# Run the game
guessing_game()
