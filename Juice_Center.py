
# """
# step 1 - user welcome
# step 2 - display menu card
# step 3 - ask for what order do you want[input - user_input, quantity, price]
# step 4 - do you want to another order(yes or no) [condition]
# step 5 - bill generate

# """
# def msg():
#     print("\n              ...Welcome to our Restratunt...            \n")
    
# def menu():

#     print("|================================================================|")
#     print("|Sr.No    :        Juice Name          :             Price       |")
#     print("|================================================================|")
#     print("| 1       :     Orange Juice           :              ₹80        |")
#     print("|                                                                |")
#     print("| 2       :     Dragon Juice           :              ₹100       |")
#     print("|                                                                |")
#     print("| 3       :     Tini Mini Juice        :              ₹80        |")
#     print("|                                                                |")
#     print("| 4       :     Pineapple Juice        :              ₹120       |")
#     print("|                                                                |")
#     print("| 5       :     Apple Juice            :              ₹100       |")
#     print("|                                                                |")
#     print("| 6       :     Grapes Juice           :              ₹60        |")
#     print("|                                                                |")
#     print("| 7       :     Mosambi Juice          :              ₹60        |")
#     print("|                                                                |")
#     print("| 8       :     Cocktail Juice         :              ₹100       |")
#     print("|                                                                |")
#     print("| 9       :     Watermelon Juice       :              ₹60        |")
#     print("|                                                                |")
#     print("| 10      :     Ganga Jamuna Juice     :              ₹80        |")
#     print("|                                                                |")
#     print("|================================================================|\n")


# def order(user_input , quantity, price):
#     item = user_input
#     while True:
#         if item == "orange juice":
#             price = 80
#             total_price = price * quantity

#         elif item == "dragoan juice":
#             price = 100
#             total_price = price * quantity
        

#         elif item == "Ganga Jamuna Juice":
#             price = 100
#             total_price = price * quantity

#         else:
#             print("\nPlease enter valid input : ")
#             return


#         print("\n     Juice Name          :         Price          :             Quantity     :     Total")  
#         print(f"\n  {item}       :         ₹{price}            :                  {quantity}     :     ₹{total_price}  ")



# msg()
# menu()

# user_input = str(input("Enter the name of juice you want : "))
# quantity = int(input("Enter quantity : "))

# order(user_input, quantity, price=0)



# Step 1: Welcome Message
def msg():
    print("\n              ...Welcome to our Restaurant...            \n")

# Step 2: Display Menu
def menu():
    print("|================================================================|")
    print("|Sr.No    :        Juice Name          :             Price       |")
    print("|================================================================|")
    print("| 1       :     Orange Juice           :              ₹80        |")
    print("| 2       :     Dragon Juice           :              ₹100       |")
    print("| 3       :     Tini Mini Juice        :              ₹80        |")
    print("| 4       :     Pineapple Juice        :              ₹120       |")
    print("| 5       :     Apple Juice            :              ₹100       |")
    print("| 6       :     Grapes Juice           :              ₹60        |")
    print("| 7       :     Mosambi Juice          :              ₹60        |")
    print("| 8       :     Cocktail Juice         :              ₹100       |")
    print("| 9       :     Watermelon Juice       :              ₹60        |")
    print("| 10      :     Ganga Jamuna Juice     :              ₹80        |")
    print("|================================================================|\n")

# Step 3: Handle Orders
def order(item, quantity, menu_prices):
    item_lower = item.lower()
    if item_lower in menu_prices:
        price = menu_prices[item_lower]
        total = price * quantity
        print("\n     Juice Name          :     Price     :   Quantity   :   Total")  
        print(f"  {item}         :     ₹{price}     :     {quantity}        :   ₹{total}")
        return total
    else:
        print("\n⚠️ Please enter a valid juice name.")
        return 0

# === Main Program ===
msg()
menu()

# Juice names mapped to prices
menu_prices = {
    "orange juice": 80,
    "dragon juice": 100,
    "tini mini juice": 80,
    "pineapple juice": 120,
    "apple juice": 100,
    "grapes juice": 60,
    "mosambi juice": 60,
    "cocktail juice": 100,
    "watermelon juice": 60,
    "ganga jamuna juice": 80
}

total_bill = 0

# Step 4: Loop for Multiple Orders
while True:
    user_input = input("Enter the name of juice you want: ").strip().lower()
    quantity = int(input("Enter quantity: "))

    total = order(user_input, quantity, menu_prices)
    total_bill += total

    another = input("\nDo you want to order another juice? (yes/no): ").strip().lower()
    if another != "yes":
        break

# Step 5: Final Bill
print("\n🧾 Final Bill Amount: ₹", total_bill)
print("🙏 Thank you for your order! Please visit again.")
