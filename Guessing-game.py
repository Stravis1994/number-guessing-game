import random

# Loop to play multiple games
while True:
    print("\n1. Play a game.")
    print("2. Exit.")
    play = int(input("Enter 1 to play or 2 to exit: "))
    if play == 2:
        print("Goodbye")
        break
    elif play == 1:
        # Gather range from user
        print("\nPick the range for the random number")
        start = int(input("Where does the range start? "))
        end = int(input("where does the range end? "))


        # Generate random number
        random_number = random.randint(start, end)
        
        # Initial variables
        score = 0
        highscore = 0
        number_of_guesses = 1

        print("\nNumber Guessing Game")
        print("\nYou have 7 guesses")
        guess = int(input(f"Guess the number between {start} - {end}: "))

        while number_of_guesses <= 7:
            if random_number == guess:
                print(f"\nCongratulations you guessed the number in {number_of_guesses} guesses.")
                break
            elif number_of_guesses == 7:
                print(f"\nI'm sorry you're out of guesses the number was {random_number}")
                break
            else:        
                if random_number < guess:
                    number_of_guesses += 1
                    print(f"You have {8 - number_of_guesses} remaining")
                    guess = int(input("Sorry your guess was to high try again: "))
                else:
                    number_of_guesses += 1
                    print(f"You have {8 - number_of_guesses} remaining")
                    guess = int(input("Sorry your guess was to low try again: "))
            
        if number_of_guesses == 1:
            score = 100
        if number_of_guesses > 1 and number_of_guesses <= 3:
            score = 75
        if number_of_guesses == 4:
            score = 50
        if number_of_guesses >= 5 and number_of_guesses <= 7:
            score = 25
        if number_of_guesses > 7:
            score = 0

        if highscore < score:
            highscore = score

        print(f"\nYour score is: {score}")
        print(f"The highscore is: {highscore}")