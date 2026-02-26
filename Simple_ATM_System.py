correct_pin = "1234"
attempts = 0

while attempts < 3:
    entered_pin = input("Enter your PIN: ")

    if entered_pin == correct_pin:
        print("PIN entered successfully.\n")
        break
    else:
        attempts += 1
        print("Incorrect PIN.")
        print("Attempts left:", 3 - attempts)

if attempts == 3:
    print("Too many incorrect attempts. Access Denied.")
    exit()

balance = 1000 
def check_balance():
    print("Your current balance is:", balance)

def deposit():
        global balance
        amount = int(input("Enter deposit amount: "))
        balance += amount
        print("Amount deposited successfully.")

def withdraw():
    global balance
    amount = int(input("Enter amout to withdraw: "))
    if amount <= balance:
        balance -= amount
        print("Please collect your cash")
    else:
        print("Insufficinet balance")

while True:
    print("\n ATM MENU")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        check_balance()
    elif choice == "2":
        deposit()
    elif choice =="3":
        withdraw() 
    elif choice == "4":
        print("Thank you. Visit Again.")
        break
    else:
        print("Invalid choice. Try again.") 

    