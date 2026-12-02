#1 len()

"""
this len() method find the length of the string 
"""
# str=input("enter the text to find length (of text):")
# length=len(str)
# print(length)


#2 .lower()
"""
this lower method is use to normalize the case. 
it converts all uppercase letters into lowercase letter
"""
# email=input("enter your mail:")
# normalized=email.lower()
# print("you email is saved as:",normalized)


#3 .upper()
"""
this lower method is use to normalize the case. 
it converts all lowercase letters into uppercase letter
"""

# email=input("enter your mail:")
# normalized=email.upper()
# print("you email is saved as:",normalized)

#4 Strip() -- it cleans the input
"""
This strip() method is used to remove the unwanted whitespaces in starting or ending entered by the user.

Scenario: A user enters their name with spaces.

User types " Tousif " with spaces.

.strip() removes spaces.

Output → Welcome, Tousif.

[Company use case: E-commerce platforms clean customer names before saving.]

"""
# name=input("enter the name :")
# cleaned_name=name.strip()
# print(cleaned_name)

#5 .replace() - correcting text
"""
it replace the string old to new 
Scenario: A user writes feedback with a typo.

User types "I love Jvaa!".

.replace() fixes typo.

Output → Corrected feedback: I love Java!.

Company use case: Customer support tools auto-correct common spelling mistakes.

"""
# feedback=input("enter the feedback:")
# corrected=feedback.replace("noo","not")
# print("your corrected feedback is",corrected)

# count()
"""
this method is used to count the occurence of word in a string
Scenario: A user enters a review.

User types "Python is great. Python is powerful.".

.count("Python") → 2.

Output → The word 'Python' appeared 2 times.

Company use case: Marketing teams analyze word frequency in customer reviews.

"""
# review=input("enter your review:")
# count=review.count("is")
# print("The (is) word occured",count,"times in a string which u entered")

# find() - means searching
"""
it returns the index of string from starting to give range if not found means return -1
Scenario: A user enters a log message.

User types "Error: Database connection failed".

.find("Database") → 7.

Output → Keyword found at position: 7.

Company use case: IT teams search logs for keywords during debugging.
"""

# log=input("enter the message:")
# pos=log.find("good")
# print("the word which u entered is found at position",pos) # it find through index 



# split() / join() — Handling Data
"""Scenario: A user enters CSV-like data.

User types "Tousif,25,Hyderabad".

.split(",") → ['Tousif','25','Hyderabad'].

.join() → "Tousif 25 Hyderabad".

Company use case: Data pipelines split CSV records into usable fields."""


data = input("Enter your details (name,age,city): ")   # User types: "Tousif,25,Hyderabad"
parts = data.split(",")
print(parts)
print("Name:", parts[0])
print("Age:", parts[1])
print("City:", parts[2])

sentence = " ".join(parts)

print("Combined:", sentence)
