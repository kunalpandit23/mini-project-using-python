
rent = int(input("enter the total rent of your flat/hostel : "))
food = int(input("Enter the total price of your food : "))
Electricity = int(input("Enter your electricity units : "))
rate_of_unit = int(input("Enter your area rate of unit : "))
persons = int(input("Enter the number of persons : "))

total_bill = Electricity * rate_of_unit

total_price = rent + food + total_bill

final_price = total_price / persons

print("you will give :",final_price)
