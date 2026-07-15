# #simple interest
# p = float(input("enter principal amount:"))
# t = float(input("enter time in years:"))
# r = float(input("enter rate of interest:"))

# si = (p * t * r) / 100
# print("simple interest is:", si)


# #area and perimeter of rectangle
# l = float(input("enter length of rectangle:"))
# b = float(input("enter breadth of rectangle:"))
# area = l * b
# perimeter = 2 * (l + b) 
# print(f'area of rectangle: {area}, perimeter of rectangle: {perimeter}')


# #average of three numbers
# a = float(input("enter first number:"))
# b = float(input("enter second number:"))
# c = float(input("enter third number:"))
# average = (a + b + c) / 3
# print("average of three numbers is",average)
# rou=round(average,2)
# print("round of precision",rou)


#swapping of two numbers without using third variable
# x = int(input("enter first number:"))
# y = int(input("enter second number:"))
# print("before swapping: x =", x, "y =", y)
# x, y = y, x
# # x = x + y
# # y = x - y
# # x = x - y
# print("after swapping: x =", x, "y =", y)

#full name formatter- read a name in lowercase and print it in title case
# first_name = input("enter first name: ")
# last_name = input("enter last name: ")
# full_name = first_name + " " + last_name
# print("full name:", full_name)
# print("full name in title case:", full_name.capitalize())

#seconds converter- read seconds and convert it into hours, minutes and seconds
# seconds = int(input("enter seconds: "))
# hours = seconds // 3600
# minutes = (seconds % 3600) // 60
# seconds_remaining = seconds % 60
# print(f"{seconds} seconds is equal to {hours} hours, {minutes} minutes, and {seconds_remaining} seconds.")


#last digit extract program
# num = int(input("enter the num:"))
# last = num%10
# print("last digit is:", last)


#string repeater & number
# word = input("enter a word:")
# n = int(input("enter a number:"))
# rep = ((word + '_') * (n-1) + word)
# print("number and string repetition:", rep)


#age in days
age = int(input("enter your age in years:"))
months = age * 12
print("you have been alive for", months, "months.")
days = age * 365
print("you have been alive for", days, "days.")
hours = days * 24
print("you have been alive for", hours, "hours.")


#currency splitter
amount = float(input("enter the amount in currency:"))
print("amount in currency:", amount)
