class BankAccount:
    # Class attribute
    total_accounts = 0

    # Constructor
    def __init__(self, name, balance):
        # Public attribute
        self.name = name

        # Private attribute
        self.__balance = balance

        # Increase total accounts
        BankAccount.total_accounts += 1

    # Read-only property
    @property
    def balance(self):
        return self.__balance

    # Instance method for depositing
    def deposit(self, amount):
        self.__balance += amount
        print("Deposit successful!")

    # Instance method for withdrawing
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful!")
        else:
            print("Not enough balance!")


# Create only one object
account = BankAccount("Ana", 5000)

# Display account information
print("Name:", account.name)
print("Balance:", account.balance)

# Deposit 1000
account.deposit(1000)

# Withdraw 500
account.withdraw(500)

# Display updated balance
print("New Balance:", account.balance)

# Display total number of accounts
print("Total Accounts:", BankAccount.total_accounts)
