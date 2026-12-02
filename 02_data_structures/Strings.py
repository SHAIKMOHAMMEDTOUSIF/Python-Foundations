# Strings
"""
strings is a sequence of characters in (letters,numbers,symbols,spaces)
* Strings are Immutable once they created , they cannot be changed directly.new strings are formed when you modify


In Python, a string is simply text enclosed in quotes (single '...', double "...", or triple '''...''' for multi-line).
 Strings are one of the most common data types, used for names, sentences, or any text. 

"""

string="Tousif"
print(string)


# Accessing Characters
"""
Strings use indexing (starting at 0).

s = "Python"
print(s[0])   # P
print(s[-1])  # n (last character)
"""

str="shaik_tousif"
print(str[6])
print(str[0:6])
print(str[3])   # with help of index it acess the elements from the string



# Slicing strings
"""
Extract parts of a string using [start:end].
example:-
s = "Python"
print(s[0:3])   # Pyt
print(s[2:])    # thon
print(s[::-1])  # nohtyP (reverse)

"""


str1="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
print(len(str1))
s=str1[:25]
print(s)
print(str1[0:10])
print(str1[::-1])
print(str1[1:])

print(str1[::-2]) # here it comes in reverse order -2 means it skips the second letter and take only 1 st letter.




# Special Slicing with step
"""
start → where slicing begins

end → where slicing stops

step → how many characters to skip each time

Think of it like walking along the letters:

Step = 1 → walk normally (every letter)

Step = 2 → skip every second letter

Step = -1 → walk backwards (reverse)

this the formula ====>               string[start:end:step]

""" 

str2="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
step=str2[0:25:4] # here it takes 1st letter and counts forward upto 4 words and and skips 4th word until it end the range  
step2=str2[0:25:6]
print(step)
print(step2)