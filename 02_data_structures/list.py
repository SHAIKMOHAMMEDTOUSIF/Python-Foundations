# List
"""
list is a collection of multiple items or different data type values stored in a single variable.

list is a ordered sequence of items.
list is a mutable type where it cane be changed, modified,etc...

list is seprated by , and enclosed with []
"""

# Creating a list

# fruits=['apple','banana','papaya','orange',1,34,45,True,3.87,] 
# print(fruits)

# # indexing a list
# basket_bag=['milk','eggs','oranges','powder','oil']
# # item=basket_bag.index("oranges")
# # print(item)

# print(basket_bag[2]) # it give the item according to index position

# # operations

# add=basket_bag+fruits # add or concatenation operation(#)
# print(add)

# Indexing the items

# students=['tousif','shaik','arfath','yaseen','umer','sufiyan']
# students[2]
# print(students[3])

# print(students[0:]) # slicing


# List Methods
#1.append()

"""append() ===> it adds the item to end of the list"""


# fruits=['banana','apple','orange','kiwi','grape']
# print("the fruits list before appending:",fruits)
# fruit=input("enter the fruit which you like :")
# fruits.append(fruit)
# print("after appending the fruits list:",fruits)


#2.extend() 
"""    here it adds the multiple items  """

# fruit1=input("enter 1st the fruits:")
# fruit2=input("enter 2nd the fruits:")

# new_fruit1=input("enter the 1st fruit to extend:")
# new_fruit2=input("enter the 2nd fruit to extend:")

# fruits=[fruit1,fruit2]
# new_fruit=[new_fruit1,new_fruit2]

# fruits.extend(new_fruit)

# print("updated list:",fruits)


# # extend() example adding items in a bag

# item1 = input("Enter first item: ")
# item2 = input("Enter second item: ")

# new_item1 = input("Enter first new item: ")
# new_item2 = input("Enter second new item: ")

# items = [item1, item2]
# new_items = [new_item1, new_item2]

# items.extend(new_items)

# print("Updated items:", items)

#3. Insert()
"""
it adds or insert the item at a particular index position
"""
# item1=input("enter the 1st item:")
# item2=input("enter the 2nd item:")
# item3=input("enter the 3rd item:")
# item4=input("enter the 4th item:")

# items=[item1,item2,item3,item4]

# new_item=input("enter the new item:")
# position=int(input("enter the position number u like to insert the new item:"))

# items.insert(position,new_item)
# print("the list after inserting an item:",items)


#4 Remove
"""     it removes the particular item or value in the list     """

# item1=input("enter the 1st item:")
# item2=input("enter the 2nd item:")
# item3=input("enter the 3rd item:")
# item4=input("enter the 4th item:")

# bag=[item1,item2,item3,item4]

# remove_item=input("enter the item which need to remove:")

# bag.remove(remove_item)
# print("the updated list after ur removing an item:",bag)


#4. pop()
"""it deletes or removes the item from the particular list based on the posiyion of item or index value and returns the item"""

# item1=input("enter the 1st item:")
# item2=input("enter the 2nd item:")
# item3=input("enter the 3rd item:")
# item4=input("enter the 4th item:")
# item5=input("enter the 5th item:")

# container=[item1,item2,item3,item4,item5]

# position=int(input("enter the position:"))
# pop_item=container.pop(position)

# print(" the item u removed:",pop_item)
# print("the updated list after poping the item",container)


# sort()
""" here the sort method arranges the list in order wise (the items will be in ascending wise == small to big)
for ( the items in descending we need add reverse=true) its for numbers

for alphabets according to aplhabetical order wise
 """

# item1=int(input("enter the 1st item:"))
# item2=int(input("enter the 2nd item:"))
# item3=int(input("enter the 3rd item:"))
# item4=int(input("enter the 4th item:"))
# item5=int(input("enter the 5th item:"))


# item=[item1,item2,item3,item4,item5]

# print("the item before you sorted:",item)

# item.sort() #in ascending
# print("the items after sorted",item)

# item.sort(reverse=True)
# print("the sorted items big to small:",item)


# Reverse
""" it reverse the list"""

# item1=int(input("enter the 1st item:"))
# item2=int(input("enter the 2nd item:"))
# item3=int(input("enter the 3rd item:"))
# item4=int(input("enter the 4th item:"))
# item5=int(input("enter the 5th item:"))


# item=[item1,item2,item3,item4,item5]

# print("the items before reversed :",item)

# item.reverse()
# print("the items after reversed : ",item)



# index()
""" it finds the position of an item"""

# item1 = input("Enter first item: ")
# item2 = input("Enter second item: ")
# item3 = input("Enter third item: ")

# search_item = input("Enter item to find: ")

# items = [item1, item2, item3]

# position = items.index(search_item)

# print("Position of", search_item, "is:", position)



# count()
""" it counts the occurence of items in a list """

# item1 = input("Enter first item: ")
# item2 = input("Enter second item: ")
# item3 = input("Enter third item: ")
# item4 = input("Enter fourth item: ")

# search_item = input("Enter item to count: ")

# items = [item1, item2, item3, item4]

# total = items.count(search_item)

# print(search_item, "appears", total, "time(s)")



# clear()
""" the remove methods removes all the items from a list"""

# item1 = input("Enter first item: ")
# item2 = input("Enter second item: ")
# item3 = input("Enter third item: ")

# items = [item1, item2, item3]

# print("Before clearing:", items)

# items.clear()

# print("after clearing",items)


# len()
""" it finds the number of items in a list """

# item1 = input("Enter first item: ")
# item2 = input("Enter second item: ")
# item3 = input("Enter third item: ")

# items = [item1, item2, item3]

# total = len(items)

# print("List:", items)
# print("Number of items:", total)

# copy()
"""it makes a copy of original list"""

# item1 = input("Enter first item: ")
# item2 = input("Enter second item: ")
# item3 = input("Enter third item: ")

# items = [item1, item2, item3]

# copied_items = items.copy()

# print("Original list:", items)
# print("Copied list:", items,copied_items)



# Map() function
"""
Step 1 — input()
Suppose the user enters:

10 20 30 40

Python receives the entire thing as a string:

"10 20 30 40"


Step 2 — .split()
Now we have:

input().split()

Suppose the user enters:

10 20 30 40

input() gives:

"10 20 30 40"

Then .split() separates the values wherever there is a space.

So:

"10 20 30 40".split()

becomes:

["10", "20", "30", "40"]



Step 3 — map(int, ...)

map(int, ...)

The int function is passed to map().

This means:

Apply int() to every item.

So Python conceptually does:

"10" → int("10") → 10

"20" → int("20") → 20

"30" → int("30") → 30

"40" → int("40") → 40

So:

["10", "20", "30", "40"]

becomes: map(int, ...)

The int function is passed to map().

This means:

Apply int() to every item.

So Python conceptually does:

"10" → int("10") → 10

"20" → int("20") → 20

"30" → int("30") → 30

"40" → int("40") → 40

So:

["10", "20", "30", "40"]

becomes: 10,20,30,40




Step 4 — list()
Now we have the results from map().

map(int, ["10", "20", "30", "40"])

This produces a map object.

We want a normal Python list.

So we use:

list(...)

Therefore:

list(map(int, ["10", "20", "30", "40"]))








USER
 ↓
10 20 30 40
 ↓
input()
 ↓
"10 20 30 40"
 ↓
.split()
 ↓
["10", "20", "30", "40"]
 ↓
map(int, ...)
 ↓
10    20    30    40
 ↓
list(...)
 ↓
[10, 20, 30, 40]
 ↓
numbers

"""

marks=list(map(int,input("enter the students marks:").split()))
print("marks:",marks)

# ex2
prices=list(map(int,input("enter the product price:").split()))
print("prices:",prices)
print("the total price",sum(prices))

#ex 3
salaries = list(map(int, input("Enter salaries: ").split()))

print("Employee salaries:", salaries)
print("Highest salary:", max(salaries))
print("Lowest salary:", min(salaries))