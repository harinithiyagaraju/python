balance=int(input("enter account balance:"))
withdraw=int(input("enter withdrawal amount:"))
if withdraw<=0:
    print("Invalid amount! Amount must be greater than zero")
elif withdraw % 100!=0:
    print("Amount must be multiple of 100")
elif withdraw>balance:
    print("Insufficient balance")
elif balance-withdraw<1000:
    print("Minimum balance of Rs.1000 must be maintained")
else:
    balance=balance-withdraw
    print("withdraw successful")
    print("Remaining Balance:",balance)
