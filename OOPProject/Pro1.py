class Account:

    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = float(balance)
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive!")
            return
        self.balance += amount
        self.transactions.append(f"Deposited USD {amount:.2f}")
        print("Amount Deposited Successfully!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdraw amount must be positive!")
            return
        if amount <= self.balance:
            self.balance -= amount
            self.transactions.append(f"Withdrew USD {amount:.2f}")
            print("Withdraw Successfully!")
        else:
            print("Insufficient balance!")

    def transfer(self, receiver, amount):
        if self.acc_no == receiver.acc_no:
            print("Cannot transfer to the same account!")
            return
        if amount <= 0:
            print("Transfer amount must be positive!")
            return
        if amount <= self.balance:
            self.balance -= amount
            receiver.balance += amount

            self.transactions.append(
                f"Transferred USD {amount:.2f} to Account {receiver.acc_no}"
            )
            receiver.transactions.append(
                f"Received USD {amount:.2f} from Account {self.acc_no}"
            )

            print("Transfer Successfully!")
        else:
            print("Insufficient Balance!")

    # Show Transaction
    def show_transaction(self):
        print("\n===================== Transaction History ===================")
        if self.transactions:
            for item in self.transactions:
                print(item)
        else:
            print("No Transaction History!")
        print("=============================================================")


class TransactionManagementSystem:
    def __init__(self):
        self.Accounts = []

    # Find Account
    def find_account(self, acc_no):
        for acc in self.Accounts:
            if acc.acc_no == acc_no:
                return acc
        return None

    # Create Account
    def Create_Account(self):
        acc_no = int(input("Enter Account No: "))
        if self.find_account(acc_no):
            print("Account number already exists!")
            return

        name = input("Enter Account Holder Name: ").strip()
        balance = float(input("Enter Balance: "))
        if balance < 0:
            print("Initial balance cannot be negative!")
            return

        acc = Account(acc_no, name, balance)
        self.Accounts.append(acc)
        print("Account Created Successfully!")

    # Deposit
    def deposit_money(self):
        acc_no = int(input("Enter Account No: "))
        acc = self.find_account(acc_no)

        if acc:
            amount = float(input("Enter Your amount to deposit: "))
            acc.deposit(amount)
        else:
            print("Account not found!")

    # Withdraw
    def withdraw_money(self):
        acc_no = int(input("Enter Account No: "))
        acc = self.find_account(acc_no)

        if acc:
            amount = float(input("Enter Amount to withdraw: "))
            acc.withdraw(amount)
        else:
            print("Account not found!")

    # Transfer
    def transfer_money(self):
        sender_no = int(input("Enter Sender Account No: "))
        receiver_no = int(input("Enter Receiver Account No: "))

        sender = self.find_account(sender_no)
        receiver = self.find_account(receiver_no)

        if sender and receiver:
            amount = float(input("Enter Transfer Money: "))
            sender.transfer(receiver, amount)
        else:
            print("Invalid Account Number!")

    # Transaction History
    def transactions_history(self):
        acc_no = int(input("Enter Account No: "))
        acc = self.find_account(acc_no)

        if acc:
            acc.show_transaction()
        else:
            print("Account Not found!")

    # Check balance
    def check_balance(self):
        acc_no = int(input("Enter Account No: "))
        acc = self.find_account(acc_no)

        if acc:
            print(f"Current Balance: ${acc.balance:.2f}")
        else:
            print("Account Not found!")

    # Display All accounts
    def display_info(self):
        print("\nNo. Account\tName\t\tBalance")
        print("===================================================")
        if not self.Accounts:
            print("No accounts available.")
        else:
            for acc in self.Accounts:
                print(f"{acc.acc_no}\t\t{acc.name}\t\t${acc.balance:.2f}")
        print("===================================================")


# ======================== Main program ==================#

def main():
    system = TransactionManagementSystem()

    while True:
        print("\n\t ================= Transaction Management =======================")
        print("\t 1. Create Account")
        print("\t 2. Deposit Money")
        print("\t 3. Withdraw Money")
        print("\t 4. Transfer Money")
        print("\t 5. View Transaction History")
        print("\t 6. Check Balance")
        print("\t 7. Display ALL Accounts")
        print("\t 8. Exit")

        try:
            choice = int(input("Enter Your choice: "))
        except ValueError:
            print("Invalid input! Please enter a number from 1 to 8.")
            continue

        try:
            if choice == 1:
                system.Create_Account()
            elif choice == 2:
                system.deposit_money()
            elif choice == 3:
                system.withdraw_money()
            elif choice == 4:
                system.transfer_money()
            elif choice == 5:
                system.transactions_history()
            elif choice == 6:
                system.check_balance()
            elif choice == 7:
                system.display_info()
            elif choice == 8:
                print("Goodbye!")
                break
            else:
                print("Invalid choice! Please try again.")
        except ValueError:
            print("Invalid numeric input! Please try again.")


if __name__ == "__main__":
    main()
