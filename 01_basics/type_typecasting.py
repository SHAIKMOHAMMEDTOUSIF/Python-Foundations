# Type()
"""
In python every value has a datatype like ( int string float etc..),
so the type() function tells what type of value it is
"""
x=2
y=7.8
z="tousif"
print(type(x))
print(type(y))
print(type(z))

name=input("enter the name:")
marks=int(input("enter the marks:"))
percentage=float(input("enter your percentage:"))

print("name:",name,"type:",type(name))
print("marks:",type(marks),"type:",type(marks))
print("percentage:",percentage,"type:",type(percentage))

# TypeCasting
"""
type casting is changing one data type into another data type using functions like int,float,string
"""
marks=input("enter your marks:")
print("before typecasting of ur marks:",marks,"type:",type(marks))
marks=int(marks)
print("after typecasting of ur marks:",marks,"type:",type(marks))

if marks>=40:
    print("your Result is pass")
else:
    print("your result is fail")

# TypeConversion
"""
typeconversion means python automatically changes the data type when it is needed
this is also called implicit conversion

to avoid errors in python program the typeconversion change the data
like 5 into 5.0
5.0+2.0 = 7.0 

in a restaurant you ordered the food 
the ordered food rate is 120
and the gst bill is 18.5
so here there are different data types. To avoid such type of errors the typeconversion change the data
like 120 into 120.0
"""
# Step 1: Take user input
marks1 = int(input("Enter marks in Subject 1: "))
marks2 = float(input("Enter marks in Subject 2: "))

# Step 2: Add marks
total = marks1 + marks2

# Step 3: Calculate average
average = total / 2

# Step 4: Print results
print("Total Marks =", total)
print("Average Marks =", average)

"""
Step-by-step explanation
User enters marks.

Example: Subject 1 = 40 (integer), Subject 2 = 35.5 (float).

Python adds them.

marks1 + marks2 → 40 (int) + 35.5 (float).

Python automatically converts 40 into 40.0 (float).

Result = 75.5.

Python divides for average.

75.5 / 2 → Result = 37.75.

Division always gives a float.

Program prints results.

Total Marks = 75.5.

Average Marks = 37.75.
"""