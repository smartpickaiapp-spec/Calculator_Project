from operations import add
from operations import divide
from operations import multiply
from operations import subtract

def getnum():
       num1 = int(input("Enter First Number :"))
       num2 = int(input("Enter Second Number :"))
       return num1, num2

History = []

while True:
    print("===== Calculator =====")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = int(input("Enter Choice :"))

    if choice == 1:
        num1, num2 = getnum()
        print(add(num1, num2))
        History.append(f"{num1}+{num2}={num1+num2}")
    elif choice == 2:
        num1, num2 = getnum()
        print(subtract(num1, num2))
        History.append(f"{num1}-{num2}={num1-num2}")
    elif choice == 3:
        num1, num2 = getnum()
        print(multiply(num1, num2))
        History.append(f"{num1}x{num2}={num1*num2}")
    elif choice == 4:
        num1, num2 = getnum()
        print(divide(num1, num2))
        History.append(f"{num1}/{num2}={num1/num2}")
    elif choice == 5:
        print("Exit")
        break
    else:
        print("Invaid choice")