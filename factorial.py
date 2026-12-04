n=int(input("enter a no."))
if n<0:
    print("factorial is not defined for negative no.")
else:    
    i=1
    while n>1:
        i=i*n
        n=n-1
    print("factorial of your no. is" , i)
