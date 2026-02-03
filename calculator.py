a = int(input("enter a number : "))
b = int(input("enter a number : "))
op = input("enter any operator (+, -, *, %, /, //, **): ")
if op == "+":
    print(a + b)

elif op == "-":
    print(a - b)

elif op == "*" or op == "x":
    print(a * b)

elif op == "%":
    if b == 0:
        print("Error: division by zero")
    else:
        print(a % b)

elif op == "/":
    if b == 0:
        print("Error: division by zero")
    else:
        print(a / b)

elif op == "//":
    if b == 0:
        print("Error: division by zero")
    else:
        print(a // b)

elif op == "**":
    print(a ** b)

else:
    print("invalid operator")
