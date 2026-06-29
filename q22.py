print("Welcome to Calci:")
print("1. Power")
print("2. Sum")
print("3. Sub")
print("4. Multiple")

a = int(input("Enter your choice: "))

if a == 1:
    b = int(input("Enter 1st Number: "))
    c = int(input("Enter 2nd Number: "))
    print("Power is", b**c)

elif a == 2:
    b = int(input("Enter 1st Number for Sum: "))
    c = int(input("Enter 2nd Number for Sum: "))
    print("Sum is", b+c)

elif a == 3:
    b = int(input("Enter 1st Number for Sub: "))
    c = int(input("Enter 2nd Number for Sub: "))
    print("Sub is", b-c)

elif a == 4:
    b = int(input("Enter 1st Number for Multiple: "))
    c = int(input("Enter 2nd Number for Multiple: "))
    print("Multiple is", b*c)

else:
    print("Invalid Choice")