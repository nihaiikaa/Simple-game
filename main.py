from game1 import stone_paper_scissors
from game2 import dice_roll_game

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