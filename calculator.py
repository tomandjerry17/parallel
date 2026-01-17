def add(num1, num2):
    return num1 + num2

def sub(num1, num2):
    return num1 - num2

def mul(num1, num2):
    return num1 * num2

def div(num1, num2):
    if num2 != 0:
        return num1 / num2
    else: print("Divisor 0 is not allowed")


while True:
    try:
        num1 = int(input("Enter first number         : \t"))
        op = input("Enter operator (+, -, *, /): \t")
        num2 = int(input("Enter second number        : \t"))
    except: print("Invalid, try again!")

    if op == "+":
        print("Result                     : \t", add(num1, num2))

    elif op == "-":
        print("Result                     : \t", sub(num1, num2))
    
    elif op == "*":
        print("Result                     : \t", mul(num1, num2))

    elif op == "/":
        print("Result                     : \t", div(num1, num2))

    else: print("Invalid operator!")

    # Ask user if they want to continue
    choice = input("Do you want to calculate again? (yes/no): ").lower()
    if choice != "yes":
        print("Calculator closed.")
        break