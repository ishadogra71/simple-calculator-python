def add(a ,b):
    return a + b

def subtract(a ,b):
    return a - b

def multiply(a , b):
    return a * b

def divide(a , b):
    if b == 0:
        return "Error , cannot divide by 0"
    else:
        return a / b

def modulus(a ,b):
    if b > a:
        return b % a
    return a % b

def pow(a , b):
    return a ** b

def get_number(prompt):
    while True:
        value = input(prompt)
        try:
            return float(value)
        except ValueError :
            print("Invalid input ... Please enter a number")

            
def show_content():
    print("1 -> ADD")
    print("2 -> SUBTRACT")
    print("3 -> MULTIPLY")
    print("4 -> DIVIDE")
    print("5 -> MODULUS")
    print("6 -> POWER")
    print("7 -> HISTORY")
    print("8 -> EXIT")


def main():
  history = []
  while(True):
    print("=========> SIMPLE CALCULATOR <========")
    show_content()
    choice = input("Enter your chtoice between (1 - 8) : ").strip()
        

    if choice == "8":
        print("Thankyou , Visit Again")
        break

    if choice not in ("1", "2", "3", "4", "5", "6", "7"):
        print("Invalid choice , select again correct choice")
        continue

    if choice == "7":
        if not history:
            print("----> No claculation done <----")
        else:
            for i , cal in enumerate(history ,start = 1):
                print(f" {i}  --> {cal}")
        continue


    num1 = get_number("Enter a first number : ")
    num2 = get_number("Enter a second number : ")

    if choice == "1":
        result = add(num1, num2)
        print(f"Result : {result}")
        history.append(f"ADD: {num1} + {num2} = {result}")

    if choice == "2":
        result = subtract(num1, num2)
        print(f"Result : {result}")
        history.append(f"SUBTRACT: {num1} - {num2} = {result}")

    if choice == "3":
        result = multiply(num1, num2)
        print(f"Result : {result}")
        history.append(f"MULTIPLY: {num1} * {num2} = {result}")

    if choice == "4":
        result = divide(num1, num2)
        print(f"Result : {result}")
        history.append(f"DIVIDE: {num1} / {num2} = {result}")
  
    if choice == "5":
        result = modulus(num1, num2)
        print(f"Result : {result}")
        history.append(f"MODULUS: {num1} % {num2} = {result}")

    if choice == "6":
        result = pow(num1, num2)
        print(f"Result : {result}")
        history.append(f"POWER: {num1} ** {num2} = {result}")

   


if __name__ =="__main__":
    main()