# Dictionary
"""
dictionary is apython data structure that is used to store the data in ( key-value) pairs

it is unordered collection of key-value pair
it is generally used when we have huge amount of data
dictionary is a mutable we can do anything like accessing updating adding etc..
dictionaries are enclosed by { }
the values can be assigned through []

"""
# dictionary methods

# get()
"""
get() method is used to retrive the value of a particular key. if the key does not exit in the dictionary means 
then it returns the none value
"""


# customer={
#     "customer_id":input("enter the customers id:"),
#     "name":input("enter the customers name:"),
#     "email":input("enter the customers mail:").lower(),
#     "city":input("enter the customers city:").title()
# }
# search_key=input("\n enter the field you want to retrive:")
# value=customer.get(search_key,"information is not available") # if the key does not exit in the dictionary means then it returns the (None) value
# print(value)



# keys() and values() and items()
"""
in this keys() method returns all keys from the dictionary
and values() method return all the values from the dictionary
"""

# print("===== EMPLOYEE INFORMATION =====")

# employee = {
#     "employee_id": input("Enter employee ID: "),
#     "name": input("Enter employee name: "),
#     "department": input("Enter department: "),
#     "salary": input("Enter salary: ")
# }
# print("\n Available all employee fields:")
# print(employee.keys())
# print("\n Available all employee values:")
# print(employee.values())
# print("\n all items in dictionary is")
# print(employee.items())

# update()
"""
it is used to add new values to keys or key value pairs or modify existing key value pairs

"""

# print("===== CUSTOMER UPDATE SYSTEM =====")

# customer = {
#     "customer_id": input("Enter customer ID: "),
#     "name": input("Enter customer name: "),
#     "email": input("Enter old email: "),
#     "city": input("Enter old city: ")
# }

# print("\nEnter Updated Information")

# new_email = input("Enter new email: ")
# new_city = input("Enter new city: ")
# phone = input("Enter phone number: ")

# customer.update(
#     {
#         "email":new_email,
#         "city":new_city,
#         "phone":phone
#     }
# )
# print("\n ===== UPDATED CUSTOMER =====")
# print(customer)

# pop()

"""
it removes specific key value pair from the dictionary
"""
# print("===== CUSTOMER INFORMATION =====")

# customer = {
#     "customer_id": input("Enter customer ID: "),
#     "name": input("Enter customer name: "),
#     "email": input("Enter customer email: "),
#     "phone": input("Enter customer phone: "),
#     "city": input("Enter customer city: ")
# }

# remove_key=input("\n enter the key field you wanted to remove:")

# removed_value=customer.pop(remove_key)

# print(removed_value)



# Setdefualt()
"""
it returns the value of a key . if the key doesn't exist it creates the key with defualt value like (NONE)
"""

# print("===== CUSTOMER REGISTRATION =====")

# customer = {
#     "customer_id": input("Enter customer ID: "),
#     "name": input("Enter customer name: "),
#     "email": input("Enter customer email: ")
# }

# city=input("\n enter the customer city:")

# customer["city"]=city

# customer.setdefault("status","regular")
# customer.setdefault("phone number","9063565967")


# customer.setdefault("job") # here it gives the defualt value is none
# customer.setdefault("salary")# here it gives the defualt value is none

# print(customer)



# Copy
"""
it creates seprate dictionary another copy of data
"""


# print("===== EMPLOYEE RECORD =====")

# employee = {
#     "employee_id": input("Enter employee ID: "),
#     "name": input("Enter employee name: "),
#     "department": input("Enter department: "),
#     "salary": input("Enter salary: ")
# }

# backup_employee = employee.copy()

# print("\nOriginal Employee Record:")
# print(employee)

# print("\nBackup Employee Record:")
# print(backup_employee)



# Clear()
"""
it removes all the key values from the dictionary

"""

# print("===== TEMPORARY ORDER DATA =====")

# order = {
#     "order_id": input("Enter order ID: "),
#     "customer_name": input("Enter customer name: "),
#     "product": input("Enter product name: "),
#     "amount": input("Enter order amount: ")
# }

# print("\nBefore Clearing:")
# print(order)

# order.clear()

# print("\nAfter Clearing:")
# print(order)


# Functions()

#len()
"""
it returns the number of key value pairs in dictionary
"""
print("===== CUSTOMER RECORD =====")
customer={
    "customer_name":input("enter the customer name:").capitalize(),
    "customer_id":input("enter the customer id:"),
    "phone":int(input("enter the customer phone number:")),
    "email":input("enter the customer mail:").lower(),
    "city":input("enter the customer city:").upper()
}
print(customer)
number_of_fields=len(customer)
print("the length of customer dictionary is:",number_of_fields)


# in function
"""
the (in) operator checks whether a particular key exist in the dictionary 
if exist means it gives TRUE
if key doesn't exist means it gives FALSE
"""

search_key=input("\nenter the key field you wanted to search:")

print(search_key in customer)