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