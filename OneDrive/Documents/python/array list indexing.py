# # array / list indexing
# arr = [1, 2, 3, 4, 5]
# # # print(len(arr))
# # # print(arr)
# # # 
# l1 = [100, "hyderabad", 3.342, True]
# l2 = ["akshaya", "madhuri", "sindhuja"]
# # print(l2)
# # print(l1)
# # print(l2[len(l2)-1])
# # print(l1[1])
# # print(l2[-1])
# # for el in l2:
# #     print(el)

# #sring slicing (sublist)
# #list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# # print(list[3:])
# # print(list [::-1])


# #append function 
# # print(list)
# # list.append(11)
# # print(list)
# list2 =[]
# for i in range(1, 11):
#     list2.append(i)

# print(list2)
# #insert
# list2.insert(4,10)

# print(list2)

# #extend 
# list2.extend([10,20,35,56,783,978])
# print(list2)

# #remove 
# list2.remove(10)
# # print(list2)

# # #pop
# # print(list2.pop(5))

# # #clear
# # #list2.clear()
# # #print(list2)

#index
#print(list2.index(3))

# # #count
# # print("count of 10 in list2", list2.count(10))

# # #sort
# # l = [22, 34, 6, 15]
# # print(l)
# # l.sort()
# # print(l)

# # #reverse
# # l.reverse()
# # print(l)

# #create and print array/list
# arr = ["seetha", "geetha", "sheela"]
# print(arr)

# a = [1, 2, 3, 4, 5]
# print(a)

# sum = 0
# for el in a:
#     sum += el

# print("the sum of all elements in the array is:", sum)

# sum = 0 
# for i in range(len(a)):
#     sum += a[i]
# print("the sum of all the elements:", sum)

# int_arr = [12, 100, 34, 45, 56, 89]
# largest_int = int_arr[0]

# for el in int_arr:
#     if el > largest_int:
#         largest_int = el
# print("the largest elements in the array is:", largest_int)


# smallest_int = int_arr[0]
# for el in int_arr:
#     if el < smallest_int:
#         smallest_int = el

# print("the smallest element in the array is:", smallest_int)


# #count elements matching a condition
# marks_arr =[25, 30, 56, 78, 96, 77, 86, 57, 90]

# count_90 = 0
# count_80 = 0
# for el in marks_arr:
#     if el > 90:
#         count_90 += 1
#     elif el > 80:
#         count_80 += 1
# print("the no of students  scoring more than 90:", count_90)
# print("the no of students  scoring more than 80:", count_80)

#append
# print(marks_arr)
# num1 = int(input("enter the 1st number:"))
# num2 = int(input("enter the 2nd number:"))
# num3 = int(input("enter the 3rd number:"))
# marks_arr.append(num1)
# print(marks_arr)
# marks_arr.append(num2)
# print(marks_arr)
# marks_arr.append(num3)
# print(marks_arr)

# list = []

# for i in range(3):
#     el = int(input("enter a number:"))
#     list.append(el)
# print(list)

# #reverse print 
# list = [34, 78, 3, 7]
# list1 = []
# for i in range(len(list)-1, -1 ,-1):
#     list1.append(list[i])
# print(list1)

#search for a value 
#rollno = [11, 34, 67, 85 ,80, 60]

# def find_ele(rollno):
#     target = int(input("enter the roll no:"))

#     flag = 0
#     for el in rollno:
#         if el == target:
#             flag = 1
#             break

#     if flag == 1:
#         print("found")
#     else: 
#         print("not found")
    
# find_ele(rollno)
# find_ele(rollno)

#2nd largest number
# n = [23, 78, 9, 53, 7, 29]
# def second_largest(n):
#     first_largest = n[0]
#     second_largest = 0

#     for el in n:
#        if el > first_largest:
#             second_largest = first_largest
#             first_largest = el
#        if el > second_largest and el < first_largest:
#             second_largest = el
#     return second_largest

# print("the second largest is:", second_largest(n))


# #even or odd
# num = [12, 8, 9 ,3, 7, 17]
# def count_odd_even(num):
#     count_even = 0
#     count_odd = 0
#     for el in num:
#         if el%2 == 0:
#             count_even +=1
#         else:
#             count_odd += 1
#     print("the total no of odd nums:", count_odd)
#     print("the total no of even nums:", count_even)

# count_odd_even(num)

# lst = [1, 8, 6, 3, 4, 5]
# lst.sort()
# print(lst)
# lst1 = sorted(lst)
# print(lst1)
#1
a = [1, 2, 3, 4, 5]
b = [4, 6, 7, 8]
print(a[0], a[2], a[-1])
#2
print(a[::-1])
#3
a.insert(0,100)
print(a)
a.append(100)
print(a)
a.insert(3,100)
print(a)
#4
c = a + b
c.sort()
print(c)
#5
count = a.count(100)

for i in range(count):
    a.remove(100)
print(a)

#6
a = [80, 90, 75, 73, 98]
a.sort()
print("highest marks in list:", a[-1])
print("lowest marks in list", a[0])
avg = sum(a)/len(a)
print(avg)

#7
for i in range(len(a)):
    print(a.pop())

#8
lst = [1,2,2,8,3,4,5]
unique = set(lst)
for el in unique:
    print(f"the no of times {el}: {lst.count(el)}")

#9

