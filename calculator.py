def calculator():
    print("Simple Calculator")
    x = float(input("Enter first number: "))
    op = input("Enter operation (+, -, *, /):")
    y = float (input("Enter second number: "))

    if op == "+":
        result = x + y 
    elif op == "-":
        result = x - y 
    elif op == "*":
        result = x * y
    elif op == "/":
        result = x / y
    else: 
        result = None
        print("Invalid operation")      

    if result  is not None: 
        print("Result:", result)
        
if __name__ == "__main__": 
    calculator()       