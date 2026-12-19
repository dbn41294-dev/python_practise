n = int(input("enter 1st number"))
m = int(input("enter 2nd number"))

opr = input("enter the operator")

if opr == "+": 
    print(n + m)
elif opr == "-" :
    print(n-m)
elif opr == "*" :
    print(n*m)
elif opr == "/" :
    if m != 0:
        print(n/m)
    else:
        print("cannot divide")
else:
    print("invalid operator")
