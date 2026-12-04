balance=15000
while balance>0:
    amount=int(input("enter your amount"))
    if amount<=0:
        print("please enter a positive value")
    elif amount>balance:
        print("insufficent balance")
    else:
        balance=balance-amount
        print("remaining balance: ", balance)
