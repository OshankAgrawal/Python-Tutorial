class ATM:
    _pin = None
    _balance = 0
    _counter = 1001
    _account_number = None

    def __init__(self):
        print("Hii Welcome to the ATM!")
        input_pin = input("Please enter your PIN to activate the card: ")
        self._pin = input_pin
        self._account_number = ATM._counter
        ATM._counter += 1
        print("Congratulations! Card activated successfully.")
        print(f"Your account number is: {self._account_number}")

    def get_account_number(self):
        print(f"Your account number is: {self._account_number}")

    def set_account_number(self, account_number):
        if type(account_number) == int and account_number >= 1001:
            self._account_number = account_number
            print(f"Account number updated to: {self._account_number}")
        else:
            print("Invalid account number. Please enter a valid integer greater than or equal to 1001.")

    def check_balance(self):
        entered_pin = input("Please enter your 4 digit PIN to check balance: ")
        if entered_pin == self._pin:
            print(f"Your current balance is: ${self._balance}")
        else:
            print("Incorrect PIN. Access denied.")

    def deposit(self):
        entered_pin = input("Please enter your 4 digit PIN to deposit money: ")
        if entered_pin == self._pin:
            amount = float(input("Enter the amount to deposit: "))
            self._balance += amount
            print(f"Successfully deposited ${amount}. New balance is: ${self._balance}")
        else:
            print("Incorrect PIN. Access denied.")

    def withdraw(self):
        entered_pin = input("Please enter your 4 digit PIN to withdraw money: ")
        if entered_pin == self._pin:
            amount = float(input("Enter the amount to withdraw: "))
            if amount <= self._balance:
                self._balance -= amount
                print(f"Successfully withdrew ${amount}. New balance is: ${self._balance}")
            else:
                print("Insufficient balance.")
        else:
            print("Incorrect PIN. Access denied.")