# Name: Bipasha Roy
# Roll Number: RU-25-10407
# Unit: 3
# Question Number: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_number, name, balance=0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must contain 6 digits.")

        self._account_number = account_number
        self.name = name
        self.__balance = balance
        self.transaction_history = ["Account opened with balance " + str(balance)]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 6

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return
        self.__balance += amount
        self.transaction_history.append("Deposited " + str(amount))
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft not allowed.")
        else:
            self.__balance -= amount
            self.transaction_history.append("Withdrawn " + str(amount))
            print("Withdrawal successful.")

    def transfer(self, other_account, amount):
        if amount <= 0 or amount > self.__balance:
            print("Transfer not possible.")
            return
        self.__balance -= amount
        other_account.__balance += amount
        self.transaction_history.append("Transferred " + str(amount))
        other_account.transaction_history.append("Received " + str(amount))
        print("Transfer successful.")

    def show_balance(self):
        print("Account holder:", self.name)
        print("Account number:", self._account_number)
        print("Balance:", self.__balance)

    def show_history(self):
        for transaction in self.transaction_history:
            print("-", transaction)

    @classmethod
    def update_interest_rate(cls, new_rate):
        cls.interest_rate = new_rate


accounts = {}

while True:
    print("\n--- BANK MENU ---")
    print("1. Create account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check balance")
    print("6. Show transaction history")
    print("7. Update bank interest rate")
    print("8. Show total accounts")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        number = input("Enter a 6-digit account number: ")
        name = input("Enter account holder name: ")
        try:
            if number in accounts:
                print("Account number already exists.")
            else:
                balance = float(input("Enter opening balance: "))
                if balance < 0:
                    print("Balance cannot be negative.")
                else:
                    accounts[number] = BankAccount(number, name, balance)
                    print("Account created.")
        except ValueError as error:
            print("Error:", error)

    elif choice in ["2", "3", "5", "6"]:
        number = input("Enter account number: ")
        if number not in accounts:
            print("Account not found.")
        elif choice == "2":
            accounts[number].deposit(float(input("Enter amount: ")))
        elif choice == "3":
            accounts[number].withdraw(float(input("Enter amount: ")))
        elif choice == "5":
            accounts[number].show_balance()
        else:
            accounts[number].show_history()

    elif choice == "4":
        sender = input("Sender account number: ")
        receiver = input("Receiver account number: ")
        if sender in accounts and receiver in accounts and sender != receiver:
            amount = float(input("Enter amount: "))
            accounts[sender].transfer(accounts[receiver], amount)
        else:
            print("Check the account numbers.")

    elif choice == "7":
        rate = float(input("Enter new interest rate: "))
        if rate >= 0:
            BankAccount.update_interest_rate(rate)
            print("New interest rate:", BankAccount.interest_rate, "%")
        else:
            print("Rate cannot be negative.")

    elif choice == "8":
        print("Total accounts:", BankAccount.total_accounts)

    elif choice == "0":
        print("Thank you for using the bank application.")
        break
    else:
        print("Invalid choice.")
