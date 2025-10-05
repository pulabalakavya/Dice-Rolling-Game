import random
history=[]
while True:
    choice=input("Role the dice? (y/n):").lower()
    if choice=='y':
        die1=random.randint(1,6)
        die2=random.randint(1,6)
        total=die1+die2
        print(f"you rolled:{die1},{die2} -> Total:{total}")
        history.append((die1,die2,total))
    elif choice=='h':
        if history:
            print("\nRoll History:")
            for i,roll in enumerate(history,1):
                print(f"Roll{i}:{roll[0]},{roll[1]} (Total:{roll[2]})")
        else:
            print("No rolls yet!")
    elif choice=='n':
        print("Thanks for playing!")
        break
    else:
        print("Invalid choice!(Try y=roll,h=history,n=exit)")                  