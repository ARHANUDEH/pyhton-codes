n=int(input("enter a no.:"))
t=9
while n>0:
    d= n%10
    if d<t:
        t=d
    n=n//10
print("the smallest no. is:", t)
