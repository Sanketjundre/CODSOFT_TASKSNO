while True:
    try:
        a = float(input("First number: "))
        b = float(input("Second number: "))
    except ValueError:
        print("Sirf number likho")
        continue

    op = input("Operation (+ - * /): ").strip()

    if op == "+":
        print("Result:", a + b)
    elif op == "-":
        print("Result:", a - b)
    elif op == "*":
        print("Result:", a * b)
    elif op == "/":
        if b == 0:
            print("Zero se divide nahi kar sakte")
        else:
            print("Result:", a / b)
    else:
        print("Galat operation")

    if input("Dobara? (y/n): ").lower() != "y":
        break