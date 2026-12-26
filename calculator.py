# print(5+6)
# print(5-6)
# print(5*6)
# print(5/6)
# print(5//6)
# print(5%6)
# print(5**6)

num1=float(input("Enter first number: "))
num2=float(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice= int(input("Enter your choice (1-4): "))

if choice == 1:
    print("Addition",num1+num2)

elif choice == 2:
    print("Subtracton",num1-num2)

elif choice == 3:
    print("Multiplication",num1*num2)

elif choice == 4:
    if num2!=0:
        print("Division",num1/num2)
    else:
        print("Error : Division by zero is not allowed")

else:
    print("Invalid choice!")




