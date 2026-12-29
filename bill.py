#This is a simple program that calculates the electricity bill based on the number of units consumed. The program prompts the user to input the number of electric units consumed and then calculates the bill amount based on the following rules:
units=int(input("electric units consumed:\n"))
fix_charge=100
amount=units*4
if units>500:
    bill=amount+108
    print("your bill is",bill,"rupees")

elif units<100:
    bill=amount-(amount*0.05)+100
    print("your bill is",bill,"rupees")

else:
    print("your bill is",amount+100,"rupee")