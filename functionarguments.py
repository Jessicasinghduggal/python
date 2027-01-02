# Practice: functions in Python

# ---------- Default arguments ----------
# Default values are used when an argument is not passed

# def average(a=9,b=1):
#     print("The average is: ",(a+b)/2)

# average(1,5)          # a=1, b=5
# average(b=8)          # a takes the default value 9

# ---------- Keyword arguments ----------
# Arguments are passed by name, so the order does not matter

# average(b=9,a=2)

# ---------- Required arguments ----------
# Parameters without defaults must all be passed

# def name(fname,mname,lname):
#     print("Hello, ",fname,mname,lname)

# name("Peter","Quill")           # error: lname is missing
# name("Peter","Quill","Gin")

# ---------- Arbitrary arguments (*args) ----------
# *numbers accepts any number of values as a tuple

# def average(*numbers):
#     sum=0
#     for i in numbers:
#         sum = sum+i
#     print("Average is: ",sum/len(numbers))

# average(3,5,9,4)

# ---------- Arbitrary keyword arguments (**kwargs) ----------
# **name accepts any number of named values as a dictionary

# def name(**name):
#     print("Hello, ",name["fname"],name["mname"],name["lname"])

# name(mname="Sara",lname="Jafa",fname="Ara")

# ---------- Return statement ----------
# return sends a value back to the place where the function was called

# def name(fname,mname,lname):
#     return "Hello, "+fname+" "+mname+" "+lname

# print(name("Sara","Jafa","Ara"))


# ---------- Calculator using functions ----------

def add(a, b):                          # returns the sum
    return a + b

def subtract(a, b):                     # returns the difference
    return a - b

def multiply(a, b):                     # returns the product
    return a * b

def divide(a, b):                       # returns the quotient
    if b == 0:                          # cannot divide by zero
        return "Error: Division by zero"
    return a / b


# Take two numbers from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Show the menu
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
choice = int(input("Enter your choice (1-4): "))

# Call the function that matches the choice
if choice == 1:
    print("Result:", add(num1, num2))
elif choice == 2:
    print("Result:", subtract(num1, num2))
elif choice == 3:
    print("Result:", multiply(num1, num2))
elif choice == 4:
    print("Result:", divide(num1, num2))
else:
    print("Invalid choice!")