#This is a simple banking system program that allows users to perform basic banking operations such as opening a new account, depositing money, withdrawing money, and checking their balance. The program uses a dictionary to store account information, including the account holder's name, balance, and PIN.
user=input("select operation\n 1. Open new account\n 2. Deposit\n 3. Withdraw\n 4. Check balance\n 5. Exit\n NOTE: please enter the number of the operation you want to perform: ")

#this dictionary stores the account information for three users: Natik, Piyush, and John. Each account is represented as a nested dictionary containing the account holder's name, balance, and PIN.
accounts = {
    "1": {'"name':"Natik", "balance": 1000.0,"pin": "1234"},
    "2": { "name":"Piyush","balance": 1500.0,"pin": "5678"},
    "3": {"name":"John", "balance": 2000.0,"pin": "9012"},
}
#this block of code checks the user's input and performs the corresponding banking operation based on the selected option. It handles opening a new account, depositing money, withdrawing money, checking balance, and exiting the program. The program also includes error handling for incorrect PIN entries and invalid inputs.


if user == "1":
#this block of code handles the process of opening a new account. It prompts the user for their name, age, sex, Aadhaar number, and a PIN for their account. After collecting this information, it creates a new entry in the accounts dictionary with an initial balance of 0 and the provided PIN. Finally, it confirms the successful creation of the account and displays the updated accounts dictionary.
    print("You have selected to open a new account.")
    name = input("Please enter your name: ")
    age = input("Please enter your age: ")
    sex = input("Please enter your sex (M/F): ")
    aadhaar = input("Please enter your Aadhaar number: ")
    password=input("Please select a pin for your account.\n")
    print(f"Account created successfully for {name}.")
    #adding to database
    accounts[name]={"balance":0,
                    "pin":password}
    print(accounts)
    
elif user == "2":
#this block of code handles the process of depositing money into an existing account. It prompts the user to select their account name from a list of predefined accounts and enter their account PIN for verification. If the entered PIN matches the stored PIN for the selected account, it allows the user to input the amount they wish to deposit. The program then updates the account balance accordingly and confirms the successful deposit. If the entered PIN is incorrect, it notifies the user and prompts them to try again.:
    print("You have selected to deposit money.")
    name1 = input("Please select your account name:\n 1. Natik \n 2. Piyush\n 3. John\n NOTE: Please select the seriel number\n ")
    pin1=(input("Enter your account pin:\n"))
    s=accounts[name1]["pin"]
    if s==pin1:
        print("ACCOUNT ACCESSED!\n")
        print("Your current balance is",accounts[name1]["balance"])
        mon=int(input("Enter amount to deposit:\n"))
        bal=accounts[name1]["balance"]+mon
        print("DEPOSITED SUCCESSFULLY\n Your balance is",bal)
        accounts[name1]["balance"]=bal

    else:
        print("INCORRECT PIN\n Please try again")

elif user=="3":
#this block of code handles the process of withdrawing money from an existing account. It prompts the user to select their account name from a list of predefined accounts and enter their account PIN for verification. If the entered PIN matches the stored PIN for the selected account, it allows the user to input the amount they wish to withdraw. The program checks if the withdrawal amount is less than or equal to the current balance. If it is, it updates the account balance accordingly and confirms the successful withdrawal. If the withdrawal amount exceeds the current balance, it notifies the user that the withdrawal is not possible. If the entered PIN is incorrect, it notifies the user and prompts them to try again.
    print("You have selected to withdraw money.")
    name1 = input("Please select your account name:\n 1. Natik \n 2. Piyush\n 3. John\n NOTE: Please select the seriel number\n ")
    pin1=(input("Enter your account pin:\n"))
    s=accounts[name1]["pin"]
    if s==pin1:
        print("ACCOUNT ACCESSED!\n")
        print("Your current balance is",accounts[name1]["balance"])
        mon=int(input("Enter amount to credit:\n"))
        amount=accounts[name1]["balance"]
        if mon<=amount:
            bal=accounts[name1]["balance"]-mon
            print("WITHDRAW SUCCESSFUL!\n Your current balance is",bal)
            accounts[name1]["balance"]=bal

        else:
            print("Withdraw not possible\n withdraw amount exceeds the current balance!\n")

    else:
        print("INCORRECT PIN!\n Please try again")

elif user=="4":
#this block of code handles the process of checking the balance of an existing account. It prompts the user to select their account name from a list of predefined accounts and enter their account PIN for verification. If the entered PIN matches the stored PIN for the selected account, it displays the current balance of that account. If the entered PIN is incorrect, it notifies the user and prompts them to try again.
    print("You have selected to check balance.")
    name1 = input("Please select your account name:\n 1. Natik \n 2. Piyush\n 3. John\n NOTE: Please select the seriel number\n ")
    pin1=(input("Enter your account pin:\n"))
    s=accounts[name1]["pin"]
    if s==pin1:
        print("ACCOUNT ACCESSED!\n")
        print("Your current balance is",accounts[name1]["balance"])

    else:
        print("INCORRECT PASSSWORD!\n Please try again")

elif user=="5":
    #this block of code handles the exit operation of the banking system program. When the user selects option 5, it displays a thank you message for using the bank service and terminates the program gracefully.
    print("Thank you for using our bank service!\n")

else:
    print("INVALID INPUT!\n Please try again\n")

    
