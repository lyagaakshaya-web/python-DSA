#conditional statements in python 

#simple if

a = 34

if a > 30: 
    print("a is greater than 30")



#if else
a = 19

if a > 20:
    print("a is greater than 20")
else:
    print("a is not greater than 20")


# elif else
a = 6

if a % 2 == 0:
    print("a is even")
elif a % 2 != 0:
    print("a is odd")
else:
    print("a is less than or equal to 5")


a, b, c = 10, 20, 30
if a > b and a > c:
    print("a is the greatest")
elif b > a and b > c:
    print("b is the greatest")
elif a == b and a == c:
    print("all are equal")
else:
    print("c is the greatest")