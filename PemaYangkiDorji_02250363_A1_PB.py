import random

def guess_number_game():
    """
    Plays a number guessing game.
    
    The computer picks a random number between 1 and 100.
    The user keeps guessing until they get it right.
    Tells the user if their guess is too high or too low.
    """
    high = 0
    low = 0
    win = 0
    random_number = random.randint(1, 100)
    user_guess = None

    while user_guess != random_number:
        response = input("Guess the number b/w 1 and 100: ")

        if not response.isdigit():
            print("Please enter a valid whole number.")
            continue

        user_guess = int(response)

        if user_guess > random_number:
            print("Too high, guess again.")
            high += 1
        elif user_guess < random_number:
            print("Too low, guess again.")
            low += 1
        else:
            print("You got it correct. Congratutions!")
            win += 1

    print()
    print("Number of times too high:", high)
    print("Number of times too low:", low)
    print()

def rock_paper_scissors_game():
    """
    Plays Rock-Paper-Scissors against the computer.
    
    User chooses 'a' for ROCK, 'b' for PAPER, or 'c' for SCISSOR.
    The computer picks a choice randomly.
    Shows who wins, loses, or if it’s a draw.
    """
    win = 0
    lose = 0
    draw = 0

    while True:
        i = input("Enter a for ROCK, b for PAPER, c for SCISSOR: ")

        x = ["rock", "paper", "scissor"]
        comp = random.choice(x)

        print("COMPUTER CHOICE:", comp.upper())

        if i == "a":
            print("YOUR CHOICE: ROCK")
        elif i == "b":
            print("YOUR CHOICE: PAPER")
        elif i == "c":
            print("YOUR CHOICE: SCISSOR")

        if (i == "a" and comp == "rock") or (i == "b" and comp == "paper") or (i == "c" and comp == "scissor"):
            draw += 1
            print("DRAW")
        elif i == "a" and comp == "paper":
            lose += 1
            print("YOU LOSE! PAPER BEATS ROCK")
        elif i == "a" and comp == "scissor":
            win += 1
            print("YOU WIN! ROCK BEATS SCISSOR")
        elif i == "b" and comp == "rock":
            win += 1
            print("YOU WIN! PAPER BEATS ROCK")
        elif i == "b" and comp == "scissor":
            lose += 1
            print("YOU LOSE! SCISSOR BEATS PAPER")
        elif i == "c" and comp == "rock":
            lose += 1
            print("YOU LOSE! ROCK BEATS SCISSOR")
        elif i == "c" and comp == "paper":
            win += 1
            print("YOU WIN! SCISSOR BEATS PAPER")

        exit = input("ENTER d TO EXIT: ")
        if exit == "d":
            break

    print("Number of wins:", win)
    print("Number of loses:", lose)
    print("Number of draws:", draw)
    print()

"""
Shows the main menu for the games.
Lets the user pick a game (1-3) or exit.
Runs the selected game or exits the program.
"""
print("Select a game (1-3):")
print("1. Guess Number Game")
print("2. Rock Paper Scissors Game")
print("3. Exit program")

choice = input("Enter your choice: ")

if choice == "1":
    guess_number_game()
elif choice == "2":
    rock_paper_scissors_game()
elif choice == "3":
    print("Bye")
else:
    print("Invalid input! Choose 1, 2, or 3 to continue.")
