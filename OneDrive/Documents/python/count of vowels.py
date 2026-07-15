#count the no. of vowels in string 
word = input("enter a word:")
count_vow = 0
count_con = 0
for ch in word:
    ch = ch.lower()
    if ch in "aeiou":
        count_vow += 1
    else:
        count_con += 1

print("the count of vowels:", count_vow)
print("the count of constants:", count_con)


#reverse count




