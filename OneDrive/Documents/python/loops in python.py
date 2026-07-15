#loops in python
#for loop

# for i in range(2, 21,2): #skip counter here we used 3 as skip counter 
#     print(i)

# #table of a number
# num = int(input("enter a number:"))
# for i in range(1, 11):
#     print(f"{num} x {i} = {num*i}")

# a = [1, 2, 3, 4, 5]
# print(a)
# print("length of a is:", len(a))
# for ele in a:
#     print(ele)

# #while loop
# #sum of first n natural numbers
# n = int(input("enter a number:"))
# i = 0
# sum = 0
# while i <= n:
#     sum += i
#     i += 1
# print(sum)

# #factorial of a number
# n = int(input("enter a number:"))
# i = 1
# factorial = 1
# while i <= n:
#     factorial *= i
#     i += 1
# print(factorial)

# for ch in "python":
#     print(ch)

# str = "akshaya"
# for ch in str:
#     print(ch)


# num = int(input("enter a number:"))
# for i in range(1, 11):
#     print(f"{num} x {i} = {num*i}")

# sum = 0
# for i in range(101):
#     sum += i
# print(sum)

# str = "programming"
# count = 0
# for ch in str:
#   if ch in "aeiou":
#     count+=1
# print(count)


#reverse numbers uding while loop
# n = 10
# i = n
# while i>0:
#   print(i, end=" ")
#   i-=1


#factorial 
# num = int(input("enter the number:"))
# factorial = 1
# for i in range(1, num+1):
#     factorial *= i
# print(factorial)

#fibonnaci series 
# num = range(1, 11)
# a, b = 0, 1
# for _ in num:
#     print(a, end=" ")
#     a, b = b, a+b

#prime numbers
# n = int(input("enter the number:"))
# count = 0
# for i  in range(2,n):
#     if n % i == 0:
#         count += 1
# if count == 2:
#     print(n,"is a prime number") 
# else:
#     print(n,"is not a prime number")


# array / list indexing
# arr = [1, 2, 3, 4, 5]
# print(len(arr))
# print(arr)
# l1 = [100, "hyderabad", 3.342, True]
# l2 = ["akshaya", "madhuri", "sindhuja"]
# print(l2)
# print(l1)
# print(l2[len(l2)-1])
# print(l1[1])
# print(l2[-1])
# for el in l2:
#     print(el)

#sring slicing (sublist)
list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(list[3:])
# print(list [::-1])


#append function 
# print(list)
# list.append(11)
# print(list)
list2 =[]
for i in range(1, 11):
    list2.append(i)

print(list2)
#insert
list2.insert(4,10)

print(list2)

#extend 
list2.extend([10,20,35,56,783,978])
print(list2)

#remove 
list2.remove(10)
print(list2)

#pop
print(list2.pop(5))

#clear
#list2.clear()
#print(list2)

#index
print(list2.index(3))

#count
print("count of 10 in list2", list2.count(10))

#sort
l = [22, 34, 6, 15]
print(l)
l.sort()
print(l)

#reverse
l.reverse()
print(l)