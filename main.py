import random

choices = ["rock", "paper", "scissors"]

def get_winner(user, computer):
    if user == computer:
        return "draw"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "user"
    else:
        return "computer"

while True:
    user_choice = input("Enter rock, paper, or scissors (or 'q' to quit): ").lower()

    if user_choice == 'q':
        print("Game exited.")
        break

    if user_choice not in choices:
        print("Invalid choice! Try again.")
        continue

    computer_choice = random.choice(choices)

    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    result = get_winner(user_choice, computer_choice)

    if result == "draw":
        print("It's a draw!")
    elif result == "user":
        print("You win! 🎉")
    else:
        print("Computer wins! 🤖")

    print("-" * 30)
