import random

# Choices
choices = ["rock", "paper", "scissors"]

# Scores
user_score = 0
computer_score = 0

print("=== Rock Paper Scissors Game ===")

while True:

    # User Input
    user_choice = input("\nEnter rock, paper, or scissors: ").lower()

    # Validate Input
    if user_choice not in choices:
        print("Invalid choice! Please try again.")
        continue

    # Computer Choice
    computer_choice = random.choice(choices)

    # Display Choices
    print("You chose:", user_choice)
    print("Computer chose:", computer_choice)

    # Game Logic
    if user_choice == computer_choice:
        print("It's a Tie!")

    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("You Win!")
        user_score += 1

    else:
        print("Computer Wins!")
        computer_score += 1

    # Display Scores
    print("\nScore Board")
    print("Your Score:", user_score)
    print("Computer Score:", computer_score)

    # Play Again
    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("\nThanks for playing!")
        break