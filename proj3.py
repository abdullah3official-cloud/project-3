class BankAccount:
  def __init__(self, account_number, name, balance=0):
     self.account_number = account_number
     self.name = name
     self.balance = balance

  def deposit(self, amount):
    if amount > 0:
        self.balance += amount
        print(f"₹{amount} deposited successfully.")
    else:
        print("Invalid deposit amount.")

  def withdraw(self, amount):
    if amount <= 0:
        print("Invalid withdrawal amount.")
    elif amount > self.balance:
        print("Insufficient balance.")
    else:
        self.balance -= amount
        print(f"₹{amount} withdrawn successfully.")

  def check_balance(self):
     print(f"Account Holder: {self.name}")
     print(f"Account Number: {self.account_number}")
     print(f"Current Balance: ₹{self.balance}")

  def account_details(self):
     print(f"Account Details")
     print(f"Name          : {self.name}")
     print(f"Account Number: {self.account_number}")
     print(f"Balance       : ₹{self.balance}")


#account create:
name = input("Enter Account Holder Name: ")
acc_no = input("Enter Account Number: ")

account = BankAccount(acc_no, name)

while True:
    print("BANK MENU")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Account Details")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
      amount = float(input("Enter amount to deposit: ₹"))
      account.deposit(amount)

    elif choice == "2":
      amount = float(input("Enter amount to withdraw: ₹"))
      account.withdraw(amount)

    elif choice == "3":
      account.check_balance()

    elif choice == "4":
      account.account_details()
    elif choice == "5":
        print("Thank you for using our banking system!")
        break

    else:
        print("Invalid choice. Please try again.")