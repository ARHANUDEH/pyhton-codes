while True:
    marks=int(input("enter your marks:"))
    if marks>=33:
        print("pass")
    else:
        print("fail")
    choice= input("check another answer sheet (yes/no)")
    if choice=="no":
        break
    
    