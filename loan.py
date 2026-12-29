#user data
age=int(input("Enter your age.\n"))
income=float(input("Enter your monthly income.\n"))
credit_score=int(input("Enter your credit score.\n"))
existing_emi=float(input("Enter existing monthly EMI\n"))
employment_status=input("Enter your employment status(employed / self-employed / unemployed )")

max_emi=income*0.40


if employment_status=="umemployed":

    print("Loan status: REJECTED\n Applicant must be  employed or self-employed.")

elif age<20 or age>60:
    print("Loan status: REJECTED\n age must be between 21 to 60 years")

elif income<25000:
    print("Loan status: REJECTED \n Minimun monthly income is 25000")

elif existing_emi>max_emi:
    print("Loan satus: REJECTED \n existing emi must be less than 40% ,of monthly income")

elif employment_status=="self-employed" and credit_score<700:
    print("Loan status: REJECTED \n for self-employed applicants credit-score must be greater than 700.")

elif employment_status=="employed" and credit_score<650:
    print("Loan status: REJECTED\n  minimum credit score is 650")

else:
    print("Loan statuS: APPROVED")