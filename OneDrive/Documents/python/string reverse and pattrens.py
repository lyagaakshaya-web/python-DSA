#string reverse
#method-1 slicing
str = "akshaya"
print(str[::-1])


#method 2 loop
for i in range(len(str)-1,-1,-1):
    print(str[i],end = "")



#pattern using nested loops
#simple right angled triangle patteren
n = int(input("enter the no.of rows you want:"))
#using for lopps
for i in range(n, -1, -1):
     print("*" * i)

#using nested loops
for i in range(n, -1, -1):
    for j in range(i):
        print("*", end = "")
    print()

#break and continue
#print all the numbers from 1-50 without multiples of 5 by using continue and stop at 37 by using break
for i in range(1, 51):
    if i>37:
        break
    elif i%5== 0:
        continue
    else:
        print(i)

