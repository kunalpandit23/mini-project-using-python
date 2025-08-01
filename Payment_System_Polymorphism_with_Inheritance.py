# Problem: Payment System (Polymorphism with Inheritance)
# Imagine you're building a payment system. There are different types of payments: CreditCard, PayPal, and Cash. Each payment method has its own way of processing the payment.

# ✅ Objective:
# Create a base class Payment with a method process_payment().

# Create 3 subclasses: CreditCard, PayPal, and Cash, each overriding process_payment().

# Use polymorphism to loop through and process each payment method.


class Payment:
    def process_payment(self):
        pass

class CreditCard(Payment):
    def process_payment(self, amount):
        print(f"Processing Credit Card payment of {amount}")

class PayPal(Payment):
    def process_payment(self, amount):
        print(f"Processing Paypal payment of {amount}")
        

class Cash(Payment):
    def process_payment(self, amount):
        print(f"Processing Cash payment of {amount}")
        

obj1 = CreditCard()
obj2 = PayPal()
obj3 = Cash()

payment_list = [obj1, obj2, obj3]

for payment in payment_list:
    payment.process_payment(1000)