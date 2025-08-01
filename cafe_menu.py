menu = {

    'Pizza': 40,
    'Pasta' : 50,
    'Burger' : 60,
    'Salad' : 70,
    'Coffee' : 80,
}

print("Welcome to our Restaurent")
print("Pizza: 40\nPasta: 50\nBurger: 60\nSalad: 70\nCoffee: 80")

order_total = 0

item1 = input("\nEnter the name of item you want to order = ")

if item1 in menu:
    order_total += menu[item1]
    print(f"\nyour order {item1} has been add to your order")

else:
    print(f"\nOrdered item {item1} is not avaliable yet!")


another_order = input("Do you want to add another item? (Yes/No)")

if another_order == "Yes":
    item2 = input("Enter the name of second item : ")

    if item2 in menu:
        order_total += menu[item2]
        print(f"\nyour order {item2} has been add to your order")

    else:
         print(f"\nOrdered item {item2} is not avaliable yet!")

print(f"\nThe total amount of items is {order_total}")