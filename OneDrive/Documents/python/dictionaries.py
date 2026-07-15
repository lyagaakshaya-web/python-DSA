#dictionaries

dict = {"Name": "akshaya", "age": 19, "city":"hyd"}
print(dict)

#display a value
print(dict["Name"])

#update a value
dict["Name"] = "seetha"

print(dict)

#delete
del dict["age"]

print(dict)

#pop
print(dict.pop("Name"))

#copy
print(dict.copy())

#keys, values, items
d = {"Name": "akshaya", "Age":19, "city":"hyd"}

print(d.keys())
print(d.values())
print(d.items())

#update operation
print(d)
d.update({"country": "India"})

print(d.get("name"))

d = {"name": "rahul","age":25,"grade":'a'}


print(d["name"])
print(d["age"])
print(d["grade"])

# key = input("enter the key")

# if d.get(key) == None:
#     print("key not found")
# else:
#     print(d.get(key))

d.update({"gmail":"rahul@gmail.com"})
d["age"] = 27
print(d)

key = input("enter a key")
if key in d:
    del d[key]

print(d)