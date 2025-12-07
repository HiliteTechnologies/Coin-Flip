
transaction_history = []

balance = 0.0

while True:
    print("\n1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    print("5. View transaction history")
    
    user = input("choose an option: ")

    if user == "1":
        print(f"current balance: ${balance:.2f}")

    elif user == "2":
        try: 
            deposit = float(input("Enter deposit amount: "))
            if deposit <= 0:
                print("Deposit must be greater than 0")
            else:    
                balance += deposit
                transaction_history.append(f"Deposited: ${deposit:.2f}")
                print(f"Deposit successful. New balance: ${balance:.2f}")
        except ValueError:
            print("Invalid amount. Please put a number.")
            
    elif user == "3":
        try:
            withdraw = float(input("How much would you like to withdraw? "))
        except ValueError:
            print("Invalid amount. Please put a number.")
        else:
            if withdraw <= 0:
                transaction_history.append(f"Withdrew: ${withdraw:.2f}")
                print("Withdrawal amount must be greater than 0")
            elif withdraw > balance:
                print("Insufficient funds")
            else:
                balance -= withdraw
                print(f"Withdrawal successful. New balance: ${balance:.2f}")

    elif user == "5":
        print(" \n Transaction History:")
        if len(transaction_history):
            print(transaction_history)
        else: 
            for item in transaction_history:
                print(item) 
    elif user == "4":
        print("You chose: ", "Exit" "\n") 
        print("Thank you for banking with us!")
        break

    else:
        print("Invalid input: Thank you for banking with us!")
