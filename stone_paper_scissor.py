import random

print("Welcome to Stone Paper Scissor!")
print("Choose one: stone, paper, or scissor")

choices = ["stone", "paper", "scissor"]

user_choice = input("Enter your choice: ").lower()

computer_choice = random.choice(choices)

print("You chose:", user_choice)
print("Computer chose:", computer_choice)

if user_choice not in choices:
    print("Oops! That is not a valid choice. Please choose stone, paper, or scissor.")

elif user_choice == computer_choice:
    print("It's a tie!")

elif user_choice == "stone" and computer_choice == "scissor":
    print("You win! Stone breaks scissor.")

elif user_choice == "paper" and computer_choice == "stone":
    print("You win! Paper covers stone.")

elif user_choice == "scissor" and computer_choice == "paper":
    print("You win! Scissor cuts paper.")

else:
    print("Computer wins! Better luck next time.")