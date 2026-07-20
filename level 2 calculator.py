print("this is my new code")
from datetime import datetime
count = 0
history = []
history_number = 1
while True: 
 print("=" * 40)
 print("          level 2 calculator")
 print("=" * 40)
 print("              Welcome!")
 today = datetime.now()
 print("=" * 40)
 print(f" date: {today.strftime("%d/%m/%Y")}")
 print(f" time: {today.strftime("%I: %M: %S %p")}")
 print("=" * 40)

 print("\nchoose an operation:")

 print("1. addition (+)")
 print("2. subtraction (-)")
 print("3. multiplication (*)")
 print("4. division (/)")
 print("5. floor division (//)")
 print("6. exponents (**)")
 print("7. modulus (%)")
 print("8. Exit ")
 print("9. calculation history")

 choice = input("enter your choice between 1-9:")
 print("you selected:", choice)

 if choice == "8":
    print("thank you for using the calculator")
    break

 else:
    try:
        a = float(input("enter the first number:"))
        b = float(input("enter the second number"))

        if choice == "1":
            result = a+b
            count += 1
            print(f"\ncalculation number: {count}")
            print(f"{a} + {b} ={result:.2f}")
            history.append(f"History #{history_number}: {a} {"+"} {b} = {result}")
            history_number += 1
        elif choice == "2":
            result = a - b
            count += 1
            print(f"\ncalculation number: {count}")
            print(f"{a} - {b} = {result:.2f}") 
            history.append(f"History #{history_number}:{a} {"-"} {b} = {result}")
            history_number += 1
        elif choice == "3":
            result = a * b
            count += 1
            print(f"\ncalculation number: {count}")
            print(f"{a} * {b} = {result:.2f}")
            history.append(f"History #{history_number}: {a} {"*"} {b} = {result}")
            history_number += 1
        elif choice == "4":
            if b == 0:
                print("error: cannot be divided by 0. ")
            else:
                result = a / b
                count += 1
            print(f"\ncalculation number: {count}")
            print(f"{a} / {b} = {result:.2f}")
            history.append(f"History #{history_number}: {a} {"/"} {b} = {result}")
            history_number += 1
        elif choice == "5":
            if b == 0:
               print("error: cannot be divided by 0")
            else:
               result = a // b
               count += 1
            print(f"\ncalculation number: {count}")
            print(f"{a} // {b} = {result:.2f}")
            history.append(f"History #{history_number}: {a} {"//"} {b} = {result}")
            history_number += 1
        elif choice == "6":
            result = a ** b
            count += 1
            print(f"\ncalculation number: {count}")
            print(f"{a} ** {b} = {result:.2f}")
            history.append(f"History #{history_number}: {a} {"**"} {b} = {result}")
            history_number += 1
        elif choice == "7":
            if b == 0:
             print("error: cannot be divided by 0")
            else:
               result = a % b
            count += 1
            print(f"\ncalculation number: {count}")
            print(f"{a} % {b} = {result:.2f}")
            history.append(f"History #{history_number}: {a} {"%"} {b} = {result}")
            history_number += 1
        elif choice == "9":
           print("calculation history")
           for item in history:
              print(item )

        else:   
         print("error: wrong operator picked")
    except ValueError:
      print("error:please enter valid numbers ")
        
    
