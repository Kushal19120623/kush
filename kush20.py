#menu driven program
def menu():
    print("1.deposit" )
    print("2.withdraw" )
    print("3.check balance" )
    print("4.exit" )

def deposit(balance):
    amount = float(input("Enter amount to deposit: "))
    balance += amount
    print(f"Deposited: {amount}. New balance: {balance}")
    return balance

def withdraw(balance):
    amount = float(input("Enter amount to withdraw: "))
    if amount <= balance:
        balance -= amount
        print(f"Withdrew: {amount}. New balance: {balance}")
    else:
        print("Insufficient funds.")
    return balance

def check_balance(balance):
    print(f"Current balance: {balance}")


balance = 0.0
while True:
    menu()
    choice = input("Enter your choice: ")
    if choice == '1':
        balance = deposit(balance)
    elif choice == '2':
        balance = withdraw(balance)
    elif choice == '3':
        check_balance(balance)
    elif choice == '4':
        print("thank you for using the banking system.")
        break
    else:
        print("Invalid choice. Please try again.")

print()

