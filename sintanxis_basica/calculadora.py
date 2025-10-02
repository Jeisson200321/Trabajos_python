# CALCULATOR

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b != 0:
        return a / b
    else:
        return 'error: division by zero'

print("welcome to my calculator...")

while True:
    a = int(input("ingrese el primer numero: "))
    b = int(input("ingrese el segundo numero: "))

    print("choose an operation: +  -  *  /  or q to quit")
    op = input("enter operation: ")

    if op == 'q':
        print("goodbye...")
        break
    elif op == '+':
        print("result:", add(a, b))
    elif op == '-':
        print("result:", sub(a, b))
    elif op == '*':
        print("result:", mul(a, b))
    elif op == '/':
        print("result:", div(a, b))
    else:
        print("invalid operation...")
