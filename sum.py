n=int(input("enter a no.:"))
total=0
for s in range (1,n+1):
    if s%2==0:
        total=total+s
print("your sum is " , total)
