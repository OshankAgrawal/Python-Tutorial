class ATM:
    pin = None
    balance = 0

    def activate_card(self):
        print("Hii Welcome to the ATM!")
        input_pin = input("Please enter your PIN to activate the card: ")
        self.pin = input_pin
        print("Congratulations! Card activated successfully.")

    def check_balance(self):
        entered_pin = input("Please enter your 4 digit PIN to check balance: ")
        if entered_pin == self.pin:
            print(f"Your current balance is: ${self.balance}")
        else:
            print("Incorrect PIN. Access denied.")

    def deposit(self):
        entered_pin = input("Please enter your 4 digit PIN to deposit money: ")
        if entered_pin == self.pin:
            amount = float(input("Enter the amount to deposit: "))
            if amount < 0:
                print("Amount should be gretater than zero")
            else:
                self.balance += amount
                print(f"Successfully deposited ${amount}. New balance is: ${self.balance}")
        else:
            print("Incorrect PIN. Access denied.")

    def withdraw(self):
        entered_pin = input("Please enter your 4 digit PIN to withdraw money: ")
        if entered_pin == self.pin:
            amount = float(input("Enter the amount to withdraw: "))
            if amount <= self.balance:
                self.balance -= amount
                print(f"Successfully withdrew ${amount}. New balance is: ${self.balance}")
            else:
                print("Insufficient balance.")
        else:
            print("Incorrect PIN. Access denied.")