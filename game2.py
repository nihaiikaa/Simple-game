import random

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