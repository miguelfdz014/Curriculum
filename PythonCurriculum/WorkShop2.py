# =============================================================================
# Workshop 2 - Working with Strings
# =============================================================================


# -----------------------------------------------------------------------------
# Step 1
# -----------------------------------------------------------------------------
# Strings are sequences of characters used to store text. As you might recall
# from previous lessons, you can create a string by enclosing text in either
# single (') or double (") quotes. For example:
#
#     greeting = 'Hello World'
#     print(greeting)  # Hello World
#
# Task: Create a variable first_name that stores the string John and a
# variable last_name that stores the string Doe. Then print first_name and
# last_name.

# first_name = 'John'
# last_name = 'Doe'
# print(first_name, last_name)  # John Doe


# -----------------------------------------------------------------------------
# Step 2
# -----------------------------------------------------------------------------
# In Python, you can combine strings using the + operator. This is called
# concatenation. Here is an example:
#
#     greeting = 'Hello' + 'World'
#     print(greeting)  # HelloWorld
#
# Task: Create a variable full_name by concatenating first_name and
# last_name. Then print full_name.

# first_name = 'John'
# last_name = 'Doe'
#
# full_name = first_name + last_name
# print(full_name)  # JohnDoe


# -----------------------------------------------------------------------------
# Step 3
# -----------------------------------------------------------------------------
# If you concatenate two strings like 'John' + 'Doe', the result is 'JohnDoe',
# with no space in between. To fix this, concatenate first_name, a string
# containing a space (' '), and last_name, in that order, using the +
# operator.

# first_name = 'John'
# last_name = 'Doe'
#
# full_name = first_name + ' ' + last_name
# print(full_name)  # John Doe


# -----------------------------------------------------------------------------
# Step 4
# -----------------------------------------------------------------------------
# Task: Create a variable address to store the employee's address. Assign it
# the string 123 Main Street, and finally print address.

# first_name = 'John'
# last_name = 'Doe'
# address = '123 Main Street'
#
# full_name = first_name + ' ' + last_name
# print(full_name)  # John Doe
# print(address)    # 123 Main Street


# -----------------------------------------------------------------------------
# Step 5
# -----------------------------------------------------------------------------
# Your address seems incomplete. You also want to add the apartment number
# where the employee lives, so you need to modify the variable.
#
# When you want to add content to the end of an existing string variable,
# you can use the augmented assignment operator +=. This is shorter than
# writing var = var + new_text. For example:
#
#     greeting = 'Hello'
#     greeting += ' World'
#     print(greeting)  # Hello World
#
# Remember that strings are immutable, so this operation does not change the
# original string. Instead, it creates a new string and reassigns it to the
# variable.
#
# Task: Use the += operator to add the string , Apartment 4B to your address
# variable.

# first_name = 'John'
# last_name = 'Doe'
# address = '123 Main Street'
# address += ', Apartment 4B'
#
# full_name = first_name + ' ' + last_name
# print(full_name)  # John Doe
# print(address)    # 123 Main Street, Apartment 4B


# -----------------------------------------------------------------------------
# Step 6 - Skipped on purpose
# -----------------------------------------------------------------------------


# -----------------------------------------------------------------------------
# Step 7
# -----------------------------------------------------------------------------
# Task: Create a variable named employee_age and assign it the integer 28.

# first_name = 'John'
# last_name = 'Doe'
# full_name = first_name + ' ' + last_name
# address = '123 Main Street'
# address += ', Apartment 4B'
# employee_age = 28


# -----------------------------------------------------------------------------
# Step 8
# -----------------------------------------------------------------------------
# Now you want to create a string that displays the employee's age.
#
# Task: Create a variable employee_info and assign it the result of
# concatenating, using the + operator:
#   - the full_name variable
#   - the string is, preceded and followed by a space (' is ')

# first_name = 'John'
# last_name = 'Doe'
# full_name = first_name + ' ' + last_name
# address = '123 Main Street'
# address += ', Apartment 4B'
# employee_age = 28
# employee_info = full_name + ' is '


# -----------------------------------------------------------------------------
# Step 9 - Skipped on purpose
# -----------------------------------------------------------------------------


# -----------------------------------------------------------------------------
# Step 10
# -----------------------------------------------------------------------------
# If you try to concatenate employee_age directly, Python raises:
#
#     TypeError: can only concatenate str (not "int") to str
#
# This happens because Python does not allow you to concatenate text
# (strings) and numbers (integers) directly.
#
# To fix this, you must first convert the number to a string using the str()
# function, which returns the string version of a value. For example:
#
#     my_num = str(45)
#     print(type(my_num))  # <class 'str'>
#
# Task: Update your employee_info assignment to convert employee_age to a
# string using str(employee_age).

# first_name = 'John'
# last_name = 'Doe'
# full_name = first_name + ' ' + last_name
# address = '123 Main Street'
# address += ', Apartment 4B'
# employee_age = 28
# employee_info = full_name + ' is ' + str(employee_age)


# -----------------------------------------------------------------------------
# Step 11
# -----------------------------------------------------------------------------
# Task: Complete the sentence by updating the employee_info assignment to
# also concatenate the string years old at the end, using the + operator.
# Remember to include a space at the beginning of your string. Finally, print
# employee_info to see the result.

# first_name = 'John'
# last_name = 'Doe'
# full_name = first_name + ' ' + last_name
# address = '123 Main Street'
# address += ', Apartment 4B'
# employee_age = 28
# employee_info = full_name + ' is ' + str(employee_age) + ' years old'
# print(employee_info)  # John Doe is 28 years old
