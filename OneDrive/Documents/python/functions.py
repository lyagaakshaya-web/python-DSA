# #functions
# def sub_two_nums(a, b):
#     return a - b

# print(sub_two_nums(5,6))
# print(sub_two_nums(10,6))
# print(sub_two_nums(5,20))

# #factorial
# def factorial(n):
#     fact = 1
#     for i in range(1, n +1):
#         fact *= i
#     return fact

# print(factorial(10))
# print(factorial(5))
# print(factorial(7))

#palindrome
# def check_palindrome(str):
#     return str == str[::-1]

# str = input("enter a string:")
# if check_palindrome(str):
#     print("it is palindrome")
# else:
#     print("not palindrome")


#moves 0's to end
# def move_zero_to_end(arr):
#     result = []
#     count_zero = 0
#     for el in arr:
#         if el == 0:
#             count_zero += 1
#         else:
#             result.append(el)

#     for i in range(count_zero):
#        result.append(0)
#     return result

# print(move_zero_to_end([]))

# #9 write a function two_sum(arr, target) that returns the indices of two numbers that add up to the target. return none if no pairs exist
# def two_sum(arr, target):
#     n = len(arr)
#     for i in range(n):
#         for j in range(i+1, n):
#             if arr[i] + arr[j] == target:
#                 return (i,j)
#     return "pair doesnot exist"

# print(two_sum([1, 2, 3, 4, 5, 6], 10))

# #9
# def two_sum(arr, target):
#     seen = {}
#     for i in range(len(arr)):
#         needed = target - arr[i]
#         if needed in seen:
#             return (seen[needed],i)
#         seen[arr[i]] = i
#     return None
# print(two_sum([1, 2, 3, 5, 6], 5))


# #8
# def find_missing_number(arr, n):
#     expected_sum = n*(n+1)//2
#     actual_sum = 0
#     for el in arr:
#         actual_sum +=el
#     missing_num = expected_sum - actual_sum
#     return missing_num

# print(find_missing_number([1, 2, 3, 4, 5, 7], 7))

#7 write a funct merge_sorted_arrays(arr1, arr2)
# def merge_sorted(arr1, arr2):
#     result = []
#     i, j = 0, 0
#     while i < len(arr1) and j < len(arr2):
#         if arr1[i] < arr2[j]:
#             result.append(arr1[i])
#             i += 1
#         else:
#             result.append(arr2[j])
#             j += 1
        
#     while i < len(arr1):
#         result.append(arr1[i])
#         i += 1
#     while j < len(arr2):
#         result.append(arr2[j])
#         j += 1

#     return result

# print(merge_sorted([2, 4, 6, 8, 10, 12], [3, 6, 9, 12, 15]))

# #1 find maximum in array
# def find_max(arr):
#     largest_num = arr[0]
#     for el in arr:
#         if el > largest_num:
#             largest_num = el
#     return largest_num

# print(find_max([1,2,3,4,5]))

# #2 sum of two arrays 
# def find_sum(arr):
#     sum = 0
#     for el in arr:
#         sum +=el
#     return sum
# print(find_sum([1,3,4,5,6]))

# #reverse 
# def reverse_array(arr):
#     rev = []
#     for i in range(len(arr)-1,-1,-1):
#         rev.append(arr[i])
#     return rev
# print(reverse_array([1,6,7,8,9]))

# #ASSINGMENT
# #second largest
# def second_largest(arr):
#     largest = arr[0]
#     second = arr[0]

#     for el in arr:
#         if el > largest:
#             second = largest
#             largest = el
#         elif el > second and el != largest:
#             second = el

#     return second

# print(second_largest([45, 69, 77, 83, 98]))
# #remove duplicates
# def second_largest(arr):
#     arr = list(set(arr))   # Remove duplicates

#     largest = arr[0]
#     second = arr[0]

#     for el in arr:
#         if el > largest:
#             second = largest
#             largest = el
#         elif el > second and el != largest:
#             second = el

#     return second

# print(second_largest([45, 69, 77, 83, 98, 98, 77]))
# #rotate array
# arr = [1, 2, 2, 3, 4, 4, 5]

# result = []

# for item in arr:
#     if item not in result:
#         result.append(item)

# print(result)

#1 count array elements
def count_characters(text):
    counts = {}
    for ch in text:
        if ch in counts:
            counts[ch] = counts[ch] +1
        else:
            counts[ch] = 1
    return counts

print(count_characters("akshaya"))

#2 anagram 
def count_characters(text):
    counts = {}
    for ch in text:
        if ch in counts:
            counts[ch] = counts[ch] + 1
        else:
            counts[ch] = 1
    return counts

def is_anagram(str1,str2):
    return count_characters(str1) == count_characters(str2)
if is_anagram("slient", "listen"):
    print("it is an anagram")
else:
    print("it is not an anagram")

#3 longest word in a sentence
def longest_word(str):
    list_of_words = str.split(" ")
    print("list of words", list_of_words)
    length_of_long = len(list_of_words[0])
    longest_word=list_of_words[0]

    for word in list_of_words:
        if len(word)> length_of_long:
            length_of_long = len(word)
            longest_word = word
    return longest_word
    
print(longest_word("is"))

#4 counts consonants and vowels

def count_vowels_consonants(word):
    vowels = set('aeiou')
    count_vowels = 0
    count_consonants = 0
    word.lower()
    print(word)
    for ch in word:
        if ch.isalpha():
            if ch in vowels:
                count_vowels += 1
            else:
                count_consonants += 1
    return (count_vowels, count_consonants)
print(count_vowels_consonants("python is  a easy programming language"))

#5 remove spaces from string without using replace() method
def remove_space(str):
    str1 = ""
    for ch in str:
        if ch != " ":
            str1 = str1 + ch

    return str1
print(remove_space("python is a easy programming language"))

#6 first non repeating character
def first_non_repeating_character(text):
    counts = {}
    for ch in text:
        if ch in counts:
            counts[ch] = counts[ch] +1
        else:
            counts[ch] = 1
    for ch in text:
        if counts[ch]==1:
            return ch
    return None
print(first_non_repeating_character("python"))


#7 check pangram(it contains all the charcters of the alphabet)
def is_pangram(str):
    str = str.lower()
    print(str)
    pangram = set('abcdefghijklmnopqrstuvwxyz')
    if str == "":
        return False
    for ch in pangram:
        if ch not in str:
            return False
    return True
print(is_pangram("The quick brown fox jumps over the lazy dog"))
if is_pangram:
    print("it is a pangram")
else:
    print("it is not a pangram")

#words in reverse order
#find all strings
#string compression

#8 factorial using recursion
def fact(n):
    if n == 1:
        return 1
    else:
        return n*fact(n-1)
    
print(fact(5))

#9 fibonacci series
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(93))

#10 recursive sum
def recursive_sum(n):
    if n == 1:
        return 1
    return n+recursive_sum(n-1)

print(recursive_sum(23))

#11
def recursive_sum(arr):
    if len(arr) == 0:
        return 0
    return arr[0]+recursive_sum(arr[1:])
print(recursive_sum([1,2,3,4,5]))

#12 recursive power
def recursive_power(base, exponent):
    if exponent == 0:
        return 1
    return base*recursive_power(base, exponent-1)
print(recursive_power(2,5))