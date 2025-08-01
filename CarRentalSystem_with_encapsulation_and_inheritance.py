# Scenario: Car Rental System
# You are building a simple Car Rental System with the following requirements:

# 🔹 Base Class: Vehicle
# Attributes:

# _brand (protected)

# _model (protected)

# __rental_price_per_day (private)

# Methods:

# show_details(): Show brand, model, and price

# get_price(): Return the rental price

# 🔹 Child Class: Car (inherits from Vehicle)
# Extra Attributes:

# seats

# fuel_type

# Method:

# calculate_rent(days): Multiply price per day with days and return final rent

# ✅ Expected Behavior
# You should be able to:

# Create a Car object

# Show details

# Get rental cost for a given number of days

# Q1: Add a Method to Apply Discount
# Add a method apply_discount(self, percent) inside Car to reduce the rental price per day using encapsulation.

# 📌 Hint: You can’t access __rental_price_per_day directly, so update it safely with a new method in the Vehicle class like set_price().

# 🔸 Q2: Add Another Child Class Bike
# Create a class Bike that also inherits from Vehicle, but has helmet_required as an extra attribute.
# Implement calculate_rent() in it too.

# 🔸 Q3: Add isinstance() check
# Write a function check_vehicle_type(obj) that prints whether the object is a Vehicle, Car, or Bike using isinstance().



class Vehicle:
    def __init__(self, brand, model, price_per_day):
        self._brand = brand
        self._model = model
        self.__rental_price_per_day = price_per_day

    def show_details(self):
        print(f"\n\nBrand : {self._brand}\nModel : {self._model}")
        print(f"Rental price per day : {self.__rental_price_per_day}")

    def get_price(self):
        return self.__rental_price_per_day
    
    def set_price(self, new_price):
        self.__rental_price_per_day = new_price

        

class Car(Vehicle):
    def __init__(self,brand, model, seats, fuel, price_per_day):
        super().__init__(brand, model, price_per_day)
        self.seats = seats
        self.fuel_type = fuel


    def calculate_rent(self, days):
        final_rent = self.get_price() * days
        print(f"Total rent of {days} days : {final_rent}")

    def apply_discount(self, percent):
        discount = self.get_price() * (percent / 100)
        new_price = self.get_price() - discount
        self.set_price(new_price)
        print(f"Applied {percent}% discount. New rental price per day: {new_price}")



class Bike(Vehicle):
    def __init__(self,brand, model, price_per_day, helmet_required):
        super().__init__(brand, model, price_per_day)
        self.helmet_required = helmet_required

    def calculate_rent(self, days):
        final_rent = self.get_price() * days
        print(f"Total rent of {days} days : {final_rent}")

    
obj1 = Car("BMW", 2020, 5, "CNG", 1500)
obj1.show_details()
print(f"Seats : {obj1.seats}\nFuel Type : {obj1.fuel_type}")

obj1.calculate_rent(10)

obj1.apply_discount(15)

obj2 = Bike("pulser 125", 2022, 500, "Yes")
obj2.show_details()
obj2.calculate_rent(5)

def check_vehicle_type(obj):
    if obj == obj1:
        print("\nbike object : ", isinstance(obj2, Bike))
        print("vehical object : ", isinstance(obj2, Bike))
        print("Car object : ", isinstance(obj2, Car))
    elif obj == obj2:
        print("\nbike object : ", isinstance(obj2, Bike))
        print("vehical object : ", isinstance(obj2, Bike))
        print("Car object : ", isinstance(obj2, Car))


check_vehicle_type(obj2)