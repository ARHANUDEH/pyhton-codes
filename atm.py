balance=10000
while True:
    print("ATM menu")
    print("1.Check balance")
    print("2.Deposit money")
    print("3.Exit")
    choice=int(input("enter any no. from 1 to 3 "))
    if choice==1:
        print("your balance is", balance)
    elif choice==2:
        amount=int(input("enter your amount"))
        balance=balance+amount
        print("your current balance is", balance)
    elif choice==3:
        print("thank you visit again")
        break
    else:
        print("invalid number selection")
        