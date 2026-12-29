#enter user income
income=float(input("Enter your annual income\n"))
tax=0

#calculatin tax
if income<=250000:
    tax=0
elif income<500000:
    tax=income*0.10
elif income<750000:
    tax=income*0.20
elif income<1000000:
    tax=income*0.30
else:
    tax=income*0.04

print("Total tax payable is", tax)