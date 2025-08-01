#  Your Task
# 1. Create a base class called Notification with a method send(message).

# Create three subclasses:

# EmailNotification

# SMSNotification

# PushNotification

# 2. Each subclass should override the send() method to display a different print message like:

# "Sending Email: <message>"

# "Sending SMS: <message>"

# "Sending Push Notification: <message>"

# 3. Create a list of objects from these subclasses and call send() for each using a loop.


import random

class Notification:

    def send(self, message):
        raise NotImplementedError("Send method not implemented!")

    def notification_type(self):
        raise NotImplementedError("Notification type method not implemented!")


class EmailNotification(Notification):

    def __init__(self, email):
        self.email = email

    def send(self, message):    
        if not self.email:
            raise ValueError("Email id Missing")
        
        print(f"Sending Email to {self.email}: Your OTP is {message}\n")
                
    
    def notification_type(self):
        return self.email


class SMSNotification(Notification):

    def __init__(self, mobile_no):
        self.mobile_no = mobile_no

    def send(self, message):
        if not self.mobile_no:
            raise ValueError("Mobile number is missing!")
        print(f"Sending SMS to {self.mobile_no}: Your OTP is {message}\n")

    def notification_type(self):
        return self.mobile_no

class PushNotification(Notification):
    def send(self, message):
        print(f"Sending Push Notification: Your OTP is {message}\n")

obj1 = EmailNotification("")
obj2 = SMSNotification("7875220213")
obj3 = PushNotification()

msg_list = [obj1, obj2, obj3]

length = 6
min_val = 10**(length - 1)
max_val = (10**length) - 1

otp = random.randint(min_val, max_val)


for msg in msg_list:
    try:
        print(f"Notification Type: {msg.notification_type()}")
        msg.send(otp)
    except Exception as e:
        print(f"Error: {e}\n")