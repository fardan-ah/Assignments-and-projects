def main():
    expression = input("Expression: ")
    x, y, z = expression.split(" ")
    interpret(int(x),y,int(z))

def interpret(x, y, z):
    if y == "+":
        print(float(x + z))
    elif y == "-":
        print(float(x - z))
    elif y == "*":
        print(float(x * z))
    elif y == "/":
        print(float(x / z))

main()