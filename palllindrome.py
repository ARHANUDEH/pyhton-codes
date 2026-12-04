n=input("enter a word")
z="" 
for i in n:
    z=i+z
if z==n:
    print("this word is pallindrome")
else:
    print("not a pallindrome")
    