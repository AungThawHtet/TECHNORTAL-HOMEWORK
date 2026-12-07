class BankAccount:
    def __init__(self, account_number, balance, account_holder_name):
        self.__account_number = account_number
        self.__balance = balance
        self.__account_holder_name = account_holder_name

    def display_account_info(self):
        print("\n--- Account Details (With Encapsulation) ---")
        print(f"Account Number: {self.__account_number}")
        print(f"Name: {self.__account_holder_name}")
        print(f"Balance: ${self.__balance:.2f}")
        print("------------------------------------")

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid.")
        else:
            self.__balance += amount
            print(
                f"New balance after depositing ${amount} : ${self.__balance}")

    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance:
            print("Invalid.")
        else:
            self.__balance -= amount
            print(
                f"New balance after withdrawing ${amount} : ${self.__balance}")

    @property
    def balance(self):
        return self.__balance

    @property
    def account_number(self):
        return self.__account_number


class SavingsAccount(BankAccount):
    MIN_BALANCE = 100

    def __init__(self, account_number, balance, account_holder_name):
        super().__init__(account_number, balance, account_holder_name)

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid.")
        elif self.balance - amount < self.MIN_BALANCE:
            print(f"Minimum of ${self.MIN_BALANCE} required.")
            print(
                f"New balance after trying to withdraw ${amount} : ${self.balance}")
        else:
            super().withdraw(amount)


if __name__ == "__main__":
    bank_acc = BankAccount("BA1234", 500, "Kyaw Kyaw")
    bank_acc.deposit(1000)
    bank_acc.display_account_info()
    bank_acc.withdraw(600)
    bank_acc.display_account_info()

    sa = SavingsAccount("SA1234", 450, "Aung Aung")
    sa.__balance = -500
    sa.withdraw(300)
    sa.display_account_info()
