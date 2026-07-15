# #STRINGS manipulation


# #len operation
# str = "akshaya"
# print(len(str))

# #upper
# print(str.upper())

# #lower
# print(str.lower())

# #capitalize and title
# print(str.capitalize())
# print(str.title())

# #strip(it removes the white spaces)
# str1 = "  akshaya  "
# print(str1)
# print(str1.strip())

# #replace
# str = "akshaya lyaga"
# print(str)

# print(str.replace("akshaya", "akshaya"))

# #split it adds commas to string 
# print(str.split(" "))
# str1 = "23, 87, 90"
# print(str1.split(","))
# str2 = "after-noon"
# print(str2.split("-"))

# #separates
# list = str2.split(",")
# print(list)
# print("-".join(list))

# #join
# l1 = ["mango", "is", "a", "summer", "fruit"]
# str3 =" ".join(l1)
# print(str3)

# #find
# print(str3.find("summer"))

# #count of the substring
# str4 = "a good book is your best friend"
# print(str4.count("a"))
# print(str3.count("is"))

# #startswith is tells wheather the string st with given substring or not and it gives output as true orfalse
# print(str4.startswith("a"))

# #endswith
# print(str3.endswith("t"))

# #isalpa it checks wheather the str is alphabet or number
# str5 = "akshaya"
# print(str5.isalpha())

# #isnum
# print(str5.isdigit())

# #isalnum
# print(str5.isalnum())

# s = "abc"
# print(s.upper().lower().capitalize())

# word = input("enter a word:")
# print(word.strip())
# print(len(word))

# str = "Akshaya"
# print(str.upper())
# print(str.count("a"))

# str1 = "good", "morning"
# str3 = "-".join(str1)
# print(str3)

# str = "iam akshaya and  im studying csd"
# print(str.split(" "))

# str = "apple,banana,mango"
# list = str.split(",")
# for el in list:
#     print(el)

file_name = "new_text.pdf"

if file_name.endswith(".txt"):
    print("Text file")
else:
    print("not text file")


str = "hello world"

if str.find("e") != -1:
    print(str.find("h"))
else:
    print("not found")
#using string slicing
# def check_palindrome(str):
#     str = str.lower().strip()
#     return str == str[::-1]
#using loop
def check_palindrome(str):
    str = str.lower().strip()
    rev = []
    for i in range(len(str)-1,-1,-1):
        rev.append(str[i])
    rev = "".join(rev)
    print(rev)
    return str == rev        

str = input("enter a string:")
if check_palindrome(str):
    print("it is palindrome")
else:
    print("it is not palindrome")

