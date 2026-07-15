#tuple in python
t = (1, 2, 3, 4, 5, 6)
print(t)

#single element update
t1 = (1,)
print(t1)

#accessing elements
print("element at index 3", t[3])
print("element at index 1", t[1])

#negative index
print(t[-1])

#slicing in tuple
print("element from index 1 to 4", t[1:5])

#length
print("length", len(t))

#concatenation


#count occureness
print(t.count(2))

#find index of value
print(t.index(3))

#max valure
print(max(t))

#min value
print(min(t))

#tuple packing
t = 1, 2, 3, "a"
print(t)
t = (1, 2, 3)
a,b,c = t
print(a)
print(b)
print(c)
