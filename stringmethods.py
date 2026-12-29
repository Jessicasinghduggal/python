#Strings are immutable in python
a="Jessica"
print(len(a))
print(a.upper())
print(a.lower())

a1="!!!!Jessica!!!!!!!!!!!!!!!"
print(a.rstrip("!"))

print(a.replace("Jessica","yes"))

b="!!!!!!!!!! JESSSSSSSSS AAAAAAA MMMMMMMM"
print(b.split(" "))

blogheading="introduction tO jS"
print(blogheading.capitalize())

str1="Welcome to the console !"
print(len(str1))
print(len(str1.center(50)))
print(str1.center(50))

print(a.count("Jessica"))

print(str1.endswith("!"))

print(str1.endswith("the",7,14))

print(str1.find("to"))

print(str1.find("tooooooo"))
# print(str1.index("tooooooo"))

print(str1.isalnum())

g="eeeeeeeeee"
print(str1.isalpha())
print(g.isalpha())

print(str1.islower())

str1="Welcome to the console !"
str4="Welcome to the console !\n"

print(str1.isprintable())
print(str4.isprintable())

str7="        "
str9=" "
print(str7.isspace())
print(str9.isspace())

str6="World Health Organisation"
print(str6.istitle())

str65="World health Organisation"
print(str65.istitle())

print(str6.startswith("World"))

print(str6.swapcase())

str55="my name is jessica"
print(str55.title())


#palindrome checker
word = input("Enter a word: ").lower()

if word == word[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")

#vowel counter
text = input("Enter a sentence: ").lower()
count = 0

for ch in text:
    if ch in "aeiou":
        count += 1

print("Number of vowels:", count)