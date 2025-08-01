# # Simulate a simple ATM interface in the console where a user can:

# # Login with an account number and PIN

# # Check balance

# # Deposit money

# # Withdraw money

# # Exit


# # with open("Acc_info.txt", "w") as f:
# #     while True:
# #         new_ac = str(input("Enter Accoount Number : "))
# #         f.write(new_ac_no)

# #         ac += new_ac_no



# # save bank acc. info


# """
# step 1 = get user information [adhar no, mobile no, full name, email'optional']  *completed

# step 2 = store this information in user_details() method        *completed

# step 3 = Bank - give user to their acc. no and ifsc code, branch name  *completed

# step 4 = merge this all details and create passbook and user and tell your acc. created successfully

# step 4 = add methods for withdraw , deposite , check balance

# """

# import random
    
# class BankAccount:
#     def __init__(self, FullName, Acc_no, adhar_no, Mobile_no):

#         self._FullName = FullName
#         self._adhar_no = adhar_no
#         self._Mobile_no =  Mobile_no
#         self._Acc_no = Acc_no
#         self.Branch = "BASMATH"
#         self.BranchAdd = "NANDED ROAD, BASMATH-431512"
#         self.IFSC = "AB0000001"


#     def user_details(self):
#         print("\nAccount Created Successfully\n")

#         print(f"Accoount Holder Name : {self._FullName}\n")
#         print(f"Account No : {self._Acc_no}\n")
#         print(f"IFCE Code: {self.IFSC}\n")
#         print(f"Adhar No : {self._adhar_no}\n")
#         print(f"Mobile No : {self._Mobile_no}\n")
#         print("_________________________________________________________________\n\n")

# class Account(BankAccount):
#     def __init__(self):
#         self.__balance = 500
    
#     @property
#     def balance(self):
#         return self.__balance
    
#     def withdraw(self, amount):
#         try:
#             if self.__balance < amount:
#                 raise ValueError("insaficient balance")
#             else:
#                 self.__balance -= amount

#         except ValueError as e:
#             print(e)
#         return self.__balance
        

#     def deposit(self, amount):
#         try:
#             if amount < 0:
#                 raise ValueError("negative value not deposite")
#             else:
#                 self.__balance += amount

#         except ValueError as e:
#             print(e)

#         return self.__balance

#     # def show(self):
#     #     print(balance)




# # CustomerName = str(input("ENTER FULL NAME : "))
# # Adhar_no = str(input("ENTER ADHAR NUMBER : "))
# # Mobile_no = str(input("ENTER MOBILE NUMBER : "))
# # new_Ac_num = random.randint(10000000000, 999999999999)


# # b = BankAccount(CustomerName, new_Ac_num,  Adhar_no, Mobile_no)

# # b.user_details()


# acc = Account()

# print(acc.deposit(10000))

# print(acc.withdraw(5000))




    #    self.__Acc_num2 = "72195440713802"
    #     self.__Acc_num3 = "76660410323802"
    #     self.__Acc_num4 = "83239899423802"
    #     self.__Acc_num5 = "87887009813802"

    
    # @property
    # def Acc_num2(self):
    #     return self.__Acc_num1
    
    # @property
    # def Acc_num3(self):
    #     return self.__Acc_num1
    
    # @property
    # def Acc_num4(self):
    #     return self.__Acc_num1
    
    # @property
    # def Acc_num5(self):
    #     return self.__Acc_num1

# # Simulate a simple ATM interface in the console where a user can:

# # Login with an account number and PIN

# # Check balance

# # Deposit money

# # Withdraw money

# # Exit


class BanckAccount():
    def __init__(self):
        self.__Acc_num1 = "78752202133802"
 

    @property
    def Acc_num1(self):
        return self.__Acc_num1
    

        
user_ac = int(input("Enter your Account No: "))
user_pin = int(input("Enter your pin: "))
if user_pin == 787522 and user_ac == 78752202133802:  


    class Account1(BanckAccount):
        def __init__(self):
            super().__init__()
            self.__pin = 123456
            self.__balance = 10000

        @property
        def pin(self):
            return self.__pin
        
        @pin.setter
        def pin(self, pin_no):

            try:
                if pin_no < 100000:
                    raise ValueError("Your PIN is less than 6 Digit:")
                elif pin_no > 999999:
                    raise ValueError("Your PIN is greater than 6 Digit:")
            
                else:
                    self.__pin += pin_no
                    print("PIN Successfully Generated")
            except ValueError as e:
                print(e)

        @property
        def balance(self):
            return self.__balance
        
        def withdraw(self, amount):
            try:
                if isinstance(amount, (int, float)) and amount <=  self.__balance:
                    self.__balance -= amount
                else:
                    raise ValueError("Insufficient funds")
            except ValueError as e:
                print(e)

        def deposit(self, amount):
            try:
                if isinstance(amount, (int,float)) and amount > 0:
                    self.__balance += amount
                else:
                    raise ValueError("Negative value can't deposit")
            except ValueError as e:
                print(e)

        def statement(self):
            print("Your balance is: ", self.__balance)



    acc = Account1()
    # pin = int(input("Please Create 6 digits pin: "))
    acc.pin = 455612

    while True:

        user_input = int(input("\nWhat do you want:\nEnter 1 for Withdraw: \nEnter 2 for Deposit: \nEnter 3 for AC. Statement: \n"))

        if user_input == 1:
            withdraw_amount = float(input("Enter Withdraw Amount: "))
            acc.withdraw(withdraw_amount)

        elif user_input == 2:       
            deposit_amount = float(input("Enter Deposit amount: "))
            acc.deposit(deposit_amount)

        elif user_input == 3:
            acc.statement()

        else:
            print("Invalid input")
        
        user_input2 = str(input("Exit: (yes/no): ")).strip().lower()

        if user_input2 == "yes":
            break

