import random

item_list = ["Rock", "Paper", "Scissor"]
user_choice = str(input("\nEnter your choice : Rock , Paper, Scissor : ")).strip()

com_choice = random.choice(item_list)

print(f"\nYour Choice = {user_choice}.  Computer Choice = {com_choice}.")

if user_choice == com_choice:
    print("\nYou both are same : Match Tie")

elif user_choice == "Rock":
    if com_choice == "Paper":
        print("\nPaper covers Rock = Computer Win !")
    else:
        print("\nRock destroys Scissor = You Win !")

elif user_choice == "Paper":
    if com_choice == "Scissor":
        print("\nScissor cut the Paper = Computer Win !")
    else:
        print("\nPaper cover Rock = You Win !")

elif user_choice == "Scissor":
    if com_choice == "Rock":
        print("\nRock destroys Scissor = Computer Win !")
    else:
        print("\nScissor cut the Paper = You Win !")

