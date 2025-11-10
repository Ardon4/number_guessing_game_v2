#Part 1: Difficulty Selection
import random
def choose_difficulty():
    print("Welcome to the Number Guessing Game!")
    print("Choose a difficulty level:")
    print("1. Easy (1 - 20)")
    print("2. Medium (1 - 50)")
    print("3. Hard (1 - 100)")

    while True:
        choice = input("Enter 1, 2,  or 3:")
        if choice == "1":
            return 1, 20
        elif choice == "2":
            return 1, 50
        elif choice == "3":
            return 1, 100
        else:
            print("Invalid choice, try again.")

#Part 2:Core Game Logic
def play_game():
    low, high = choose_difficulty()
    secret_number = random.randint(low, high)
    attempts = 0

    print(f"\n I'm thinking of a number between {low} and {high}. Can you guess it?")
    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < low or guess > high:
                print(f" Stay in range! Choose a number between {low} and {high}.")
                continue
            if guess < secret_number:
                print("Too low! Try a higher number.")
            elif guess > secret_number:
                print("Too high! Try a lower number.")
            else:
                print(f"Correvt! You guessed it in {attempts} attempts.")
                break
            #Give a hint every 3 wrong guesses
            if attempts % 3 == 0:
                if secret_number > guess:
                    print("Hint|: The number is slightly higher!")
                else:
                    print("Hint: The number is slightly lower!")
        except ValueError:
                print("Please enter a valid number.")
        
play_game()

#Part 3: Replay option
#Making the game loop so you dont have to restart the program manually every time
#Step 1: Wrap the game in a loop
#I'll put the exisiting play_game function inside a while loop that asks the player if they want to play again
def play_game():
    import random
    secret_number = random.randint(1, 20) #Adjust range as needed
    attempts = 0
    print("I'm thinking of a number between 1 and 20. Can you guess it?")
    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try a higher number.")
        elif guess > secret_number:
            print("Too high! Try a lower number.")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            break #Exit the guessing loop

#Step 2: Add the replay prompt
while True:
    play_game()
    replay = input("Do you want to play again? (yes/no):").strip().lower()
    if replay != "yes":
        print("Thanks for playing! Goodbye.")
        break
#Dictionary to store high scores per difficulty
high_scores = {
    "Easy": None,
    "Medium": None,
    "Hard": None
}
difficulty_map = {"1": "Easy", "2": "Medium", "3": "Hard"}
while True:
    #Step 1: 
    print("Choose a difficulty level:")
    print("1. Easy (1 - 20)")
    print("2. Medium (1 - 50)")
    print("3. Hard (1 - 100)")

    while True:
        choice = input("Enter 1, 2, or 3: " ).strip()
        if choice in ["1", "2", "3"]:
            difficulty = difficulty_map[choice]
            break
        else:
            print("Invalid input. Try again.")
    #step 2: Run my existing play_game logic
    import random
    max_number = 20 if choice == "1" else 50 if choice == "2" else 100
    secret_number = random.randint(1, max_number)
    attempts = 0
    print(f"\n I'm thinking of a number between 1 and {max_number}. Can you guess it? ")
    while True:
        try:
            guess = int(input("Enter your guess:"))
        except ValueError:
            print("Please enter a valid number!")
            continue
        attempts += 1

        if guess < secret_number:
            print("Too low! Try a higher number.")
        elif guess > secret_number:
            print("Too high! Try a lower number.")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            break
    #Step 3 : Update high score
    if high_scores[difficulty] is None or attempts < high_scores[difficulty]:
        high_scores[difficulty] = attempts
        print(f"New high score for {difficulty}!{attempts} attempts. ")
    else:
        print(f"Current high score for {difficulty}: {high_scores[difficulty]} attempts.")
    #Step 4: Ask to replay
    replay = input("Do you want to play again? (yes/no):").strip().lower()
    if replay != "yes":
        print("Thanks for playing! Goodbye")
        break




