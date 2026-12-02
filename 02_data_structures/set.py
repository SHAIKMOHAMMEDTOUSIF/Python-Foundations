# SET
"""
set is ann unoredered collection of unique items
set is mutable data type
here indexing is not valid because the items are unordered
set removes the duplicate values
the set is recognized with items is {}
set()


"""
# Add()
# """     here in the add method it adds one element to the set   """
# skills=set(input("enter employee skills:").split())
# new_skills=input("enter the new skills:")
# skills.add(new_skills)
# print(skills)


# update
"""     add multiple items to set """

# skills=set(input("enter the skills:").split())
# new_skills=set(input("enter the new skills:").split())

# skills.update(new_skills)
# print(skills)

# # removes()
# """    remove method removes a specified element and if the item doesn't exist means it produces an error  """

# print("\n the skills before revoving a skill:",skills)
# removed_skills=input("enter the skill you wanted to remove:")# here u entered skills is not available means it raises an error

# skills.remove(removed_skills)
# print("the set after removing a skill:",skills)



# Discard()
""" it safely removes an item . if there is no item it does not raise an error"""

# permissions = set(input("Enter employee permissions: ").split())

# remove_permission = input("Enter permission to remove: ")

# permissions.discard(remove_permission)

# print("\nUpdated permissions:")
# print(permissions)


#Union
"""union() returns all unique elements from two sets."""


# mobile_customers = set(input("Enter mobile app customer IDs: ").split())

# web_customers = set(input("Enter website customer IDs: ").split())

# all_customers = mobile_customers.union(web_customers)

# print("\nAll unique customers:")
# print(all_customers)

# intersection
""" finds the common items from the both sets  """

# python_team = set(input("Enter Python team employees: ").split())

# java_team = set(input("Enter Java team employees: ").split())

# common_employees = python_team.intersection(java_team)

# print("\nEmployees in both teams:")
# print(common_employees)



# Difference
""" it finds what is missing from the 1st set and 2nd set   """

# registered_customers = set(
#     input("Enter registered customer IDs: ").split()
# )

# purchased_customers = set(
#     input("Enter customers who purchased: ").split()
# )

# pending_customers = registered_customers.difference(purchased_customers)

# print("\nCustomers who have not purchased:")
# print(pending_customers)




# Is subset
"""     Check Whether All Required Items Exist 
if the items exist mean it writes true
if the items does not exist means it writes false     """

# required_skills = set(
#     input("Enter required skills: ").split()
# )

# candidate_skills = set(
#     input("Enter candidate skills: ").split()
# )

# result = required_skills.issubset(candidate_skills)

# print("\nDoes candidate have all required skills?")
# print(result)


# is superset
"""
checks whether a set contains another set 
Check Whether All Required Items Are Contained 
here the if the set 1 contains the items 
this issuperset checks whether this set set 2 contains the 1st set it means it gives true or else false
"""

required_permissions = set(input("Enter required permissions: ").split())

employee_permissions = set(input("Enter employee permissions: ").split())

result = employee_permissions.issuperset(required_permissions)

print("\nDoes employee have all required permissions?")
print(result)