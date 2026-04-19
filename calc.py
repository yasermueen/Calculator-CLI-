import sys
import re

def showHelp():
    print("Simple calc")
    print("Usage: python calc.py \"expression\"")
    print("Only for positive integers. Allowed operators are +, -, /, *")

def parseExpr(expr):
    operandStack = []
    operatorStack = []

    formattedExpr = expr.replace(" ", "")
    
    num = None
    for i in formattedExpr:
        if i in "0123456789":
            digit = int(i)
            if num == None:
                num = digit
            else:
                num = (num*(10)) + digit
        elif i in "+-*/":
            if num != None:
                operandStack.append(num)
            else:
                sys.exit(f"Invalid expression: Expected number, got '{i}'")

            num = None
            operatorStack.append(i)

        else:
            sys.exit(f"Invalid expression: Unidentified character '{i}'")

    if num == None:
        sys.exit("Invalid expression: Expected number at end")

    operandStack.append(num)

    return (operandStack, operatorStack)


    print(formattedExpr)

if(len(sys.argv) != 2):
    showHelp()
    sys.exit(0)

if sys.argv[1] == '--help':
    showHelp()
    sys.exit(0)

operandStack, operatorStack = parseExpr(sys.argv[1])

print(operandStack)
print(operatorStack)

