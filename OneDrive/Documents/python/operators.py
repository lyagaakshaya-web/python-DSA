#arithematic operators

a,b = 10,4

print("a + b =", a + b) #addition
print("a - b =", a - b) #subtraction
print("a * b =", a * b) #multiplication
print("a / b =", a / b) #division
print("b // a =", b// a) #floor division
print("b % a =", b % a) #modulus


#relational operators
a, b = 34, 34

print("a > b =", a > b) #greater than
print("a < b =", a < b) #less than
print("a >= b =", a >= b) #greater than or equal to
print("a <= b =", a <= b) #less than or equal to
print("a == b =", a == b) #equal to
print("a != b =", a != b) #not equal to


#assignment operators
#'=' is the assignment operator
a = 25
a += 1 #a = a + 1
print(a)
a -= 1 #a = a - 1
print(a)
a *= 1 #a = a * 1
print(a)
a /= 1 #a = a / 1
print(a)
a%= 1 #a = a % 1
print(a)


#logical operators
a = 40
print(a < 50 and a == 40) #and operator
print(a > 20 or a < 50) #or operator
print(not(a < 50 and a == 40)) #not operator


#membership operators
a = [1, 2, 3, 4, 5]
print(3 in a) #in operator
print(6 not in a) #not in operator