import datetime

def SaveData(data):
    with open("cal_history.txt", "a") as f:
        f.write(data + "\n")
        

while True:
    print()
    print("Welcome to calculator")
    print()
    print("1 for addition")
    print("2 for subtraction")
    print("3 for multiplication")
    print("4 for division")
    print("5 for break")
    print("6. Show History")
    print()

    choice = int(input("Enter Your Choice : "))
    

    if choice == 1:
        num1 = int(input("Enter 1st Number : "))
        num2 = int(input("Enter 2nd Number : "))
        res = num1 + num2
        print("Result : ", res)
        SaveData(f"{num1} + {num2} = {res} Calculated At : {datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")}")

    elif choice == 2:
        num1 = int(input("Enter 1st Number : "))
        num2 = int(input("Enter 2nd Number : "))
        res = num1 - num2
        print("Result : ", res)
        SaveData(f"{num1} - {num2} = {res} Calculated At : {datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")}")

    elif choice == 3:
        num1 = int(input("Enter 1st Number : "))
        num2 = int(input("Enter 2nd Number : "))
        res = num1 * num2
        print("Result : ", res)
        SaveData(f"{num1} * {num2} = {res} Calculated At : {datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")}")

    elif choice == 4:

        if num2 == 0:
            print("ZeroDivisionError : Division By Zero")
            SaveData(f"ZeroDivisionError : Division By Zero At {datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")}")
        else:
            num1 = int(input("Enter 1st Number : "))
            num2 = int(input("Enter 2nd Number : "))
            res = num1 / num2
            print("Result : ", res)
            SaveData(f"{num1} / {num2} = {res} Calculated At : {datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")}")

    elif choice == 5:
        print("Thanku.....")
        break

    elif choice == 6:
        with open("cal_history.txt","r") as f:
            content = f.read()
            print(content)


    else:
        print("Invalid........")
