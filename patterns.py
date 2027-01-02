# Practice: pattern and number programs

# ---------- 1. Right triangle of stars ----------
rows = int(input("Enter number of rows: "))

# Row i has i stars
# for i in range(1, rows + 1):
#     print("*" * i)

# ---------- 2. Pyramid ----------
# Each row has (rows - i) spaces followed by (2*i - 1) stars
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))


# ---------- 3. Reverse a number (1234 -> 4321) ----------
num = int(input("Enter a positive number: "))
reverse = 0                            # builds the reversed number

while num > 0:                         # repeat until no digits are left
    digit = num % 10                   # take the last digit
    reverse = reverse * 10 + digit     # add it to the result
    num = num // 10                    # remove the last digit

print("Reversed number:", reverse)


# ---------- 4. GCD using the Euclidean method ----------
# GCD is the largest number that divides both numbers
a = int(input("First number: "))
b = int(input("Second number: "))

while b != 0:                          # stop when the remainder becomes 0
    a, b = b, a % b                    # b becomes a, the remainder becomes b

print("GCD:", a)                       # a now holds the GCD