import random
while True:
    choice = input("enter y to play(e to exit)").lower()
    if choice == "y" or choice == "Y":
        a = random.randint(1,6)
        b = random.randint(1,6)
        print(a,",",b)
    elif choice =="e" or choice == "E":
        print("thanks for playing")
        break
    else:
        print("Invalid choice")
        
