#
user=input("select operation\n 1. Open new account\n 2. Deposit\n 3. Withdraw\n 4. Check balance\n 5. Exit\n NOTE: please enter the number of the operation you want to perform: ")
john_doe_balance = 1000
jane_smith_balance = 2000
alice_johnson_balance = 3000

if user == "1":
    print("You have selected to open a new account.")
    name = input("Please enter your name: ")
    age = input("Please enter your age: ")
    sex = input("Please enter your sex (M/F): ")
    aadhaar = input("Please enter your Aadhaar number: ")
    print(f"Account created successfully for {name}.")
    balance = 0
    # Code to open a new account goes here
elif user == "2":
    print("You have selected to deposit money.")
    name = input("Please enter your account name:\n 1. John Doe\n 2. Jane Smith\n 3. Alice Johnson\n NOTE: please enter the number of your account name: ")
    if name == "1":
        account_name = "John Doe"
        balance = john_doe_balance
        user_input = input(f"Your current balance is {balance}. How much would you like to deposit? ")
        deposit_amount = float(user_input)
        if deposit_amount > 0:
            balance += deposit_amount
            print(f"Deposit successful. Your new balance is {balance}.")  
            john_doe_balance = balance  # Update the global balance variable  
        else:
            print("Invalid deposit amount. Please try again.")
    elif name == "2":
        account_name = "Jane Smith"
        balance = jane_smith_balance
        user_input = input(f"Your current balance is {balance}. How much would you like to deposit? ")
        deposit_amount = float(user_input)
        if deposit_amount > 0:
            balance += deposit_amount
            print(f"Deposit successful. Your new balance is {balance}.")    
            jane_smith_balance = balance  # Update the global balance variable
        else:
            print("Invalid deposit amount. Please try again.")
    elif name == "3":
        account_name = "Alice Johnson"
        balance = alice_johnson_balance
        user_input = input(f"Your current balance is {balance}. How much would you like to deposit? ")
        deposit_amount = float(user_input)
        if deposit_amount > 0:
            balance += deposit_amount
            print(f"Deposit successful. Your new balance is {balance}.")    
            alice_johnson_balance = balance  # Update the global balance variable
        else:
            print("Invalid deposit amount. Please try again.")
    # Code to deposit money goes here
elif user == "3":
    print("You have selected to withdraw money.")
    user_input = input("Please enter your account name:\n 1. John Doe\n 2. Jane Smith\n 3. Alice Johnson\n NOTE: please enter the number of your account name: ")
    if user_input == "1":
        account_name = "John Doe"
        balance = john_doe_balance
        withdraw_amount = float(input(f"Your current balance is {balance}. How much would you like to withdraw? "))
        if 0 < withdraw_amount <= balance:
            balance -= withdraw_amount
            print(f"Withdrawal successful. Your new balance is {balance}.")
            john_doe_balance = balance  # Update the global balance variable
        else:
            print("Invalid withdrawal amount. Please try again.")
    elif user_input == "2":
        account_name = "Jane Smith"
        balance = jane_smith_balance
        withdraw_amount = float(input(f"Your current balance is {balance}. How much would you like to withdraw? "))
        if 0 < withdraw_amount <= balance:
            balance -= withdraw_amount
            print(f"Withdrawal successful. Your new balance is {balance}.")
            jane_smith_balance = balance  # Update the global balance variable
        else:
            print("Invalid withdrawal amount. Please try again.")
    elif user_input == "3":
        account_name = "Alice Johnson"
        balance = alice_johnson_balance
        withdraw_amount = float(input(f"Your current balance is {balance}. How much would you like to withdraw? "))
        if 0 < withdraw_amount <= balance:
            balance -= withdraw_amount
            print(f"Withdrawal successful. Your new balance is {balance}.")
            alice_johnson_balance = balance  # Update the global balance variable
        else:
            print("Invalid withdrawal amount. Please try again.")
    # Code to withdraw money goes here
elif user == "4":
    print("You have selected to check your balance.")
    user_input = input("Please enter your account name:\n 1. John Doe\n 2. Jane Smith\n 3. Alice Johnson\n NOTE: please enter the number of your account name: ")
    if user_input == "1":
        account_name = "John Doe"
        balance = john_doe_balance
        print(f"Your current balance is {balance}.")
    elif user_input == "2":
        account_name = "Jane Smith"
        balance = jane_smith_balance
        print(f"Your current balance is {balance}.")
    elif user_input == "3":
        account_name = "Alice Johnson"
        balance = alice_johnson_balance
        print(f"Your current balance is {balance}.")
    # Code to check balance goes here
elif user == "5":
    print("Thank you for using our banking services.")
    # Code to exit the program goes here
else:
    print("Invalid input. Please try again.")