# Operators
''' Operators are special symbols in python that perform the actinons on operands or value '''
# Arithemetic Operator
"""
+ is addition operator
- is subtraction operator
* is multiplication operator
/ is divsion operator
** is exponent operator
%  is modulus operator
// is floor division operator
"""
# num1= int(input("enter a 1st number:"))
# num2=int(input("enter a 2nd number:"))

# print("the sum of two numbers is:",num1+num2) # adds the number

# print("the subtract of two numbers is:",num1-num2) # subtract two numbers

# print("the div of two numbers is:",num1/num2) # the 2nd number divides the 1st nmbr and gives the result

# print("the exponent of two numbers is:",num1**num2) 

# print("the modulo of two numbers is:",num1%num2) # 2nd nmbr divides 1st nmbr and gives the remainder

# print("the floor division of two numbers is:",num1//num2) # if result get in any float means the it turns into whole nmbr

# Assignment Operator 
"""
assignment operator is used to store the values and update the values in variables.

= is aasignment operator
+= is add and assign operator
-= is subtract and assign operator
*= is multiply and assign operator
/= is division and assign operator

"""
x=int(input("enter a number:"))

x+=int(input("enter a number to add:"))
print("after addition , the value is:",x)

x-=int(input("enter a number to subtract:"))
print("after subtract , the value is:",x)

x*=int(input("enter a number to multiply:"))
print("after multiply , the value is:",x)

x/=int(input("enter a number to division:"))
print("after division , the value is:",x)



# Comparison Operator
"""
the comparison operator always compares the two values . and they give the answer in the form of (true)
or (false)
== it checks if two values are same then it returns True or else give false
!= it checks iftwo values are not same then it returns True or else it gives false
> it checks if left value is greater than right value it returns True or else false
< it checks if left value is smaller than right value it returns True or else False
>= it checks if left value is greater than or equal to rigth value it returns True or else False
<= it checks if left value is smaller than or equal to right value it returns True or else False
"""

number1=int(input("enter the 1st number:"))
number2=int(input("enter the 2nd number:"))
print("is 1st num is equal to 2nd num?",number1==number2)
print("is 1st num is not equal to 2nd num?",number1!=number2)
print("is 1st num is greater than  2nd num?",number1>number2)
print("is 1st num is less than 2nd num?",number1<number2)
print("is 1st num is greater than or equal to 2nd num?",number1>=number2)
print("is 1st num is less than or equal to 2nd num?",number1<=number2)

# Logical Operator
"""
the logical operaton are used to combined the conditions and helps python to decide (True or false)
when checking multiple rules together.
Definition: Logical operators combine conditions and give results as True or False.

and → Both conditions must be True.

or → At least one condition must be True.

not → Flips the answer (True → False, False → True).
"""
# Step 1: Take user input
marks = int(input("Enter your marks: "))
id_card = input("Do you have an ID card? (yes/no): ")

# Step 2: Check exam eligibility using AND
eligible = (marks >= 35) and (id_card == "yes")
print("Are you eligible to write the exam?", eligible)

# Step 3: Check pass/fail using OR
grace = input("Do you have grace marks? (yes/no): ")
passed = (marks >= 35) or (grace == "yes")
print("Did you pass the exam?", passed)

# Step 4: Use NOT to flip result
print("Are you NOT eligible?", not eligible)