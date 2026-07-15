# # name greeting
firstname = input("enter your first name:")
lastname = input("enter your last name:")

print("hello", firstname, lastname, "welcome to python programming")

# # #temperature conversion
celsius = float(input("enter temperature in celsius:"))
fahrenheit = (celsius * 9/5) + 32
print("temperature in fahrenheit is:", fahrenheit)

#  #circle area calculation
radius = float(input("enter radius of circle:"))
area = 3.14 * radius * radius
print("area of circle is:", area)

# # #swap two variables
a = int(input("enter first number:"))
b = int(input("enter second number:"))
print("before swapping a =", a, "b =", b)
c = a
a = b
b = c
print("after swapping a =", a, "b =", b)

# #type checker
x = input("enter a value:")
print(type(x))

#grade calculator
marks = float(input("enter your marks:"))
if marks >= 90:
    print("grade is A")
elif marks >= 80:
    print("grade is B")
elif marks >= 70:
    print("grade is C")
elif marks >= 60:
    print("grade is D")
else:
    grade = "fail"
print("your grade is:", grade)

#leap year checker
year = int(input("enter a year:"))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "is a leap year")
else:
    print(year, "is NOT a leap year")

#vowel or consonant checker
char = input("enter a character:")
char = char.lower()
vowels = ['a', 'e', 'i', 'o', 'u']
if char.isalpha():
    if char in vowels:
        print(char, "is a vowel")
    else:
        print(char, "is a consonant")
else:
    print("please enter a valid character")

#mini calculator
num1 = float(input("enter first number:"))
num2 = float(input("enter second number:"))
operation = input("enter operation (+, -, *, /):")

if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    result = num1 / num2
elif operation == "%":
    result = num1 % num2

print("result:", result)