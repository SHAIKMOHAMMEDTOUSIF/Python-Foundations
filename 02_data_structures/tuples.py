# Tuples
""" 
Tuple is collection of multiple values or items with different datatypes stored in a single variable
tuples are also ordered collection of items
tuples normally uses round brackets

tuples are immutable once if we create tuples it cant be changed or modified


"""
# creating tuple

# students=('tousif','umer','yaseen','arfath','sufiyan')
# print(students)

# student=tuple(input("enter the username:").split())
# print(student)
# tuples Methods

#1.count()

"""
count() tells us how many times a particular value appears in a tuple.

"""

# item=tuple(input("enter the items with seprated space:"))

# search_item=input("enter the item to couunt:")
# result=item.count(search_item)
# print("you searched item ",search_item,"has appeared for",result,"times")

# index()
"""
the index tells where the value is presented . in a tuple if two same values are present means 
it tells the first value position 
here it returns the value
"""
item=tuple(input("enter the items:").split())
print("values:",item)
print("first item:",item[0])
print("second item:",item[1])
print("third item:",item[2])