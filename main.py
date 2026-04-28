
import random

def stone_paper_scissors():
    print("\nStone Paper Scissors Game")
    print("1. Stone")
    print("2. Paper")
    print("3. Scissors")

    user = int(input("Enter your choice: "))
    computer = random.randint(1, 3)

    if user == 1:
        user_choice = "Stone"
    elif user == 2:
        user_choice = "Paper"
    else:
        user_choice = "Scissors"

    if computer == 1:
        comp_choice = "Stone"
    elif computer == 2:
        comp_choice = "Paper"
    else:
        comp_choice = "Scissors"

    print("You chose:", user_choice)
    print("Computer chose:", comp_choice)

    if user == computer:
        print("Match Draw!")
    elif (user == 1 and computer == 3) or (user == 2 and computer == 1) or (user == 3 and computer == 2):
        print("You Win!")
    else:
        print("Computer Wins!")

def dice_roll_game():
    print("\nDice Roll Game")

    user = random.randint(1, 6)
    computer = random.randint(1, 6)

    print("You rolled:", user)
    print("Computer rolled:", computer)

    if user > computer:
        print("You Win!")
    elif user < computer:
        print("Computer Wins!")
    else:
        print("Match Draw!")

while True:
    print("\nMenu")
    print("1. Stone Paper Scissors")
    print("2. Dice Roll Game")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        stone_paper_scissors()
    elif choice == 2:
        dice_roll_game()
    elif choice == 3:
        print("Thank you 😊")
        break
    else:
        print("Invalid choice")