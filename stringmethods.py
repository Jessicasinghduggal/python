# Practice: string methods

# Strings are immutable in Python: methods return a new string
# and do not change the original
a = "Jessica"
print(len(a))                  # len(): number of characters -> 7
print(a.upper())               # upper(): all capitals -> JESSICA
print(a.lower())               # lower(): all small letters -> jessica

a1 = "!!!!Jessica!!!!!!!!!!!!!!!"
print(a1.rstrip("!"))          # rstrip(): removes "!" from the right end only

print(a.replace("Jessica", "yes"))   # replace(): swaps one text for another

b = "!!!!!!!!!! JESSSSSSSSS AAAAAAA MMMMMMMM"
print(b.split(" "))            # split(): breaks the string into a list at each space

blogheading = "introduction tO jS"
print(blogheading.capitalize())      # capitalize(): first letter capital, rest small

str1 = "Welcome to the console !"
print(len(str1))               # length before centering -> 24
print(len(str1.center(50)))    # length after centering -> 50
print(str1.center(50))         # center(): pads with spaces to put the text in the middle

print(a.count("Jessica"))      # count(): how many times the text appears -> 1

print(str1.endswith("!"))             # endswith(): does it end with "!"? -> True
print(str1.endswith("the", 7, 14))    # checks only positions 7 to 13 -> True

print(str1.find("to"))         # find(): position of the first match -> 8
print(str1.find("tooooooo"))   # find() returns -1 if the text is not found
# print(str1.index("tooooooo"))  # index() is like find() but raises an error if not found

print(str1.isalnum())          # isalnum(): only letters and numbers? -> False (spaces, !)

g = "eeeeeeeeee"
print(str1.isalpha())          # isalpha(): only letters? -> False
print(g.isalpha())             # -> True

print(str1.islower())          # islower(): are all letters small? -> False

str1 = "Welcome to the console !"
str4 = "Welcome to the console !\n"

print(str1.isprintable())      # isprintable(): can every character be displayed? -> True
print(str4.isprintable())      # -> False, because of \n

str7 = "        "
str9 = " "
print(str7.isspace())          # isspace(): only whitespace? -> True
print(str9.isspace())          # -> True

str6 = "World Health Organisation"
print(str6.istitle())          # istitle(): does every word start with a capital? -> True

str65 = "World health Organisation"
print(str65.istitle())         # -> False, "health" starts with a small letter

print(str6.startswith("World"))  # startswith(): does it begin with "World"? -> True

print(str6.swapcase())         # swapcase(): capitals become small and small become capital

str55 = "my name is jessica"
print(str55.title())           # title(): capitalises the first letter of every word


# Palindrome checker
word = input("Enter a word: ").lower()

if word == word[::-1]:         # [::-1] reverses the string
    print("Palindrome")
else:
    print("Not a palindrome")


# Vowel counter
text = input("Enter a sentence: ").lower()
count = 0

for ch in text:                # check each character one by one
    if ch in "aeiou":
        count += 1

print("Number of vowels:", count)