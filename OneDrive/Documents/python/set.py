# #set operations set are unordered

# s = {1, 2, 3, 4, 5}
# s1 = set([6, 7,  8, 9, 10])
# print(s)
# print(s1)

# #add operation it adds one element in the set
# s.add(2)
# print(s)

# #update operation it adds multiple elements in the set 
# s.update("abc")
# print(s)

# #remove
# s.remove(4)
# print(s)

# #discard it doesnot give error when we entered not extising number
# s.discard(8)
# print(s)

# #pop
# print(s.pop())

# #convert list to tuple
# print(list(s))
# print(tuple(s))

# #clear
# # print(s.clear(2))

# #union
# print(s|s1 or s.union(s1))

# #intersection
# print(s & s1 or s.intersection(s1))

# #difference
# print(s - s1 or s.difference)

# #issubset
# s1 = {2,7,8,90}
# s2 = {2,7}
# print(s2.issubset(s1))

# s = {1, 2}
# s.update([4,5], [6])
# print(s)
# print(len(s))

# s2 = {1, 2, 3, 4, 5}
# print(s | s2)
# print(s & s2)

# print(s <= s2)
# print(s2 >= s)
# print(s2 <= s)

# s = [1, 2, 3, 4, 5, 7, 4, 6 ,8, 4]
# a = set(s)
# print(a)

a = "akshaya"
a = set(a)
print(a)
vowel = set("aeiou")

if vowel <= a:
    print("all the vowels are present")
else:
    print("all the vowels are not present")

s = "my name is akshaya"
a = set(s)
print(a)
print(len(a))


