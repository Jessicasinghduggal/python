# Practice: loops in Python

# ---------- for loop ----------

# Loop through each character of a string
# name="Jessica"
# for i in name:
#     print (i)
#     if(i=="s"):              # extra message whenever the letter is "s"
#         print("this is something special.")

# Loop through a list, then through each letter of every item (nested loop)
# colors=["red","green","blue"]
# for color in colors:
#     print(color)
#     for i in color:
#         print(i)

# range(5) gives 0 to 4
# for k in range(5):
#     print(k)

# Print 1 to 5
# for k in range(5):
#     print(k+1)

# range(start, stop, step): 5, 7, 9 ... 19 (stop is not included)
# for k in range(5,20,2):
#     print(k)


# ---------- while loop ----------

# Keep asking until the user enters a number greater than 38
# i = int(input("Enter the number: "))
# print (i)
# while(i<=38):
#     i = int(input("Enter the number: "))
#     print (i)
# print("Done with the loop.")

# Countdown; else runs when the condition becomes False
# count=5
# while(count>0):
#     print(count)
#     count = count -1
# else:
#     print("i am inside else")


# ---------- do-while style loop ----------

# Python has no do-while, so use "while True" with break.
# The body runs at least once. This prints 0 to 99.
i = 0
while True:
    print(i)
    i = i + 1
    if i % 100 == 0:       # stop when i reaches 100
        break


# ---------- break ----------

# break exits the loop completely (prints the table of 5 up to 10)
# for i in range (12):
#     if (i==10):
#         break
#     print("5X",i+1,"=",5*(i+1))
# print("Left the loop")


# ---------- continue ----------

# continue skips only the current turn and moves to the next one
for i in range(12):
    if i == 10:                      # skips 5 x 11
        print("Skip the iteration")
        continue
    print("5X", i + 1, "=", 5 * (i + 1))


# ---------- Multiplication table ----------

n = int(input("Enter a number: "))

for i in range(1, 11):          # i goes from 1 to 10
    print(n, "x", i, "=", n * i)


# ---------- Prime number check ----------

n = int(input("Enter a number: "))

if n < 2:                       # 0, 1 and negatives are not prime
    print("Not a prime number")
else:
    for i in range(2, int(n ** 0.5) + 1):   # check up to the square root
        if n % i == 0:                      # a divisor was found
            print("Not a prime number")
            break
    else:                                   # runs only if the loop did not break
        print("Prime number")