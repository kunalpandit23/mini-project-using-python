import random


print("Let's start the number guessing game.\n")


while True:
    com_number = random.randint(1, 100)     #computer number
    attempts = 0
    print("Guess the number between 1-100 \n")


    while attempts < 5:
        user_number = input("Enter your number : ")

        if not user_number.isdigit():
            print("print enter valid number ")
            continue

        user_number = int(user_number)
        attempts += 1

        if user_number < com_number:
            print("too small")

        elif user_number > com_number:
            print("to larger")

        else :
            print("Congratulation you guess the correct number in ", attempts , 'attempts')
            break

    else:
        print(f"Your {attempts} attempts are over.")
        print(f"The correct number was {com_number}. Better luck next time!\n")

    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing! ")
        break

   
#    Want a project challenge based on this?

# 🎯 Challenge: Add difficulty levels (easy = 10 attempts, medium = 7, hard = 5)