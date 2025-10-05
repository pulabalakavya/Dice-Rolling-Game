import random
print("Welcome to Dice Battle!")
while True:
    choice=input("play round? (y/n):").lower()
    if choice=='y':
        player=random.randint(1,6)
        computer=random.randint(1,6)
        print(f"you rolled:{player}")
        print(f"computer rolled:{computer}")
        if player>computer:
            print("you wins this round!")
        elif player<computer:
            print("Computer wins this round") 
        else:
            print("Its a tie")
    elif choice=='n':
        print("Game over! Thanks for playing!")
        break
    else:
        print("Invalid input! please enter y or n.")               
