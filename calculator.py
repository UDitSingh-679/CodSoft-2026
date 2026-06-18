def main():
    print("--- Simple Calculator ---")
    
    try:
        num1 = float(input("Enter first number: "))
    except ValueError:
        print("Invalid number.")
        return
        
    print("Select operation:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    
    choice = input("Enter choice (1/2/3/4 or +,-,*,/): ")
    
    try:
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid number.")
        return

    if choice in ['1', '+']:
        res = num1 + num2
        print(f"{num1} + {num2} = {res}")
    elif choice in ['2', '-']:
        res = num1 - num2
        print(f"{num1} - {num2} = {res}")
    elif choice in ['3', '*']:
        res = num1 * num2
        print(f"{num1} * {num2} = {res}")
    elif choice in ['4', '/']:
        if num2 == 0:
            print("Cannot divide by zero!")
        else:
            res = num1 / num2
            print(f"{num1} / {num2} = {res}")
    else:
        print("Invalid operation choice.")

if __name__ == "__main__":
    main()
