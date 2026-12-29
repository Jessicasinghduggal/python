# Practice: arithmetic operators and a simple calculator

# print(5+6)     # addition -> 11
# print(5-6)     # subtraction -> -1
# print(5*6)     # multiplication -> 30
# print(5/6)     # division, gives a decimal -> 0.833...
# print(5//6)    # floor division, rounds down -> 0
# print(5%6)     # modulus, gives the remainder -> 5
# print(5**6)    # power, 5 to the power 6 -> 15625

# Take two numbers from the user; float() allows decimals
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Show the menu
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice (1-4): "))

# Perform the chosen operation
if choice == 1:
    print("Addition", num1 + num2)

elif choice == 2:
    print("Subtraction", num1 - num2)

elif choice == 3:
    print("Multiplication", num1 * num2)

elif choice == 4:
    if num2 != 0:    # dividing by zero is not possible
        print("Division", num1 / num2)
    else:
        print("Error: Division by zero is not allowed")

else:
    print("Invalid choice!")