
def calculator():
    a = float(input("number1:"))
    b = float(input("number2:"))
    op = input("Operator (+,-,*,/): ")

    if op == "+":
        print(a + b)
    elif op == "-":
        print(a - b)
    elif op == "*":
        print(a * b)
    elif op == "/":
        print(a / b)
    else:
        print("Error")

calculator()
