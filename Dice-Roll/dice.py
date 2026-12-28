import random

dice = random.randint(1,6)

while True:
    userInput = input("Roll the dice? (y/n) : ").lower()

    if userInput != 'y' and userInput != 'n':
        print("invalid choice, try again")

    if userInput == 'y':
        while True:
            try:
                guess = int(input("Take a guess (1-6): "))

                if 1 <= guess <= 6:
                    if guess == dice:
                        print("You gussesd it right")
                    else:
                        print("your guess is wrong")
                    break
                else:
                    print("Please enter a number between 1 and 6.")

            except ValueError:
                print("Invalid input! Please enter an integer.")
        print(f"Rolling dice: {dice}")
    else :
        print("Next Time")
        break


