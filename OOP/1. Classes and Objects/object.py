class Atm:

    def __init__(self):   # constructor - special method which gets invoked at the time of object creation 
        self.pin = ""
        self.balance = 0

    def menu(self):
        while True:
            user_input = input("""
            Hello, how would you like to proceed?
            1. Enter 1 to create a new pin
            2. Enter 2 to check your balance
            3. Enter 3 to deposit money
            4. Enter 4 to withdraw money
            5. Enter 5 to exit
            """)
            if user_input == "1":
                self.create_pin()
            elif user_input == "2":
                self.check_balance()
            elif user_input == "3":
                self.deposit_money()
            elif user_input == "4":
                self.withdraw_money()
            elif user_input == "5":
                print("Thank you for using our ATM.")
                break

    def create_pin(self):
        new_pin = input("Enter your new pin: ")
        if not new_pin:
            print("Pin cannot be empty.")
            return
        self.pin = new_pin
        print("Your new pin has been created successfully.")

    def check_balance(self):
        if not self.pin:
            print("Please create a pin first.")
            return
        entered_pin = input("Enter your pin to check balance: ")
        if entered_pin == self.pin:
            print(f"Your current balance is: Rs.{self.balance}")
        else:
            print("Incorrect pin. Please try again.")

    def deposit_money(self):
        if not self.pin:
            print("Please create a pin first.")
            return
        entered_pin = input("Enter your pin to deposit money: ")
        if entered_pin == self.pin:
            amount = float(input("Enter the amount to deposit: "))
            self.balance += amount
            print(f"Rs.{amount} has been deposited. Your new balance is: Rs.{self.balance}")
        else:
            print("Incorrect pin. Please try again.")

    def withdraw_money(self):
        if not self.pin:
            print("Please create a pin first.")
            return
        entered_pin = input("Enter your pin to withdraw money: ")
        if entered_pin == self.pin:
            amount = float(input("Enter the amount to withdraw: "))
            if amount <= self.balance:
                self.balance -= amount
                print(f"Rs.{amount} has been withdrawn. Your new balance is: Rs.{self.balance}")
            else:
                print("Insufficient balance.")
        else:
            print("Incorrect pin. Please try again.")

# Driver code 
atm = Atm()
atm.menu()
