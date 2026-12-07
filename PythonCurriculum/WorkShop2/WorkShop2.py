# =============================================================================
#  Workshop 2: Working with Strings
# =============================================================================


# -----------------------------------------------------------------------------
#  Step 1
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
#  Step 2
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
#  Step 3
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
#  Step 4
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
#  Step 5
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
#  Step 6 (Skipped on purpose)
# -----------------------------------------------------------------------------


# -----------------------------------------------------------------------------
#  Step 7
# -----------------------------------------------------------------------------
# Task: Create a variable named employee_age and assign it the integer 28.

# first_name = 'John'
# last_name = 'Doe'
# full_name = first_name + ' ' + last_name
# address = '123 Main Street'
# address += ', Apartment 4B'
# employee_age = 28


# -----------------------------------------------------------------------------
#  Step 8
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
#  Step 9 (Skipped on purpose)
# -----------------------------------------------------------------------------


# -----------------------------------------------------------------------------
#  Step 10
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
#  Step 11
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


# -----------------------------------------------------------------------------
#  Step 12
# -----------------------------------------------------------------------------
# Now you are going to use the str() function one more time. Just like with
# the age, you must convert any numeric variable to a string before
# concatenating it with other text.
#
# Task: Create a variable named experience_years and assign it the integer 5.
# Then create a variable experience_info and assign it a string formed by
# concatenating, using the + operator:
#   - the string 'Experience: '
#   - the experience_years variable (converted to a string)
#   - the string ' years'
# Finally, print the result to the terminal.

# first_name = 'John'
# last_name = 'Doe'
# full_name = first_name + ' ' + last_name
# address = '123 Main Street'
# address += ', Apartment 4B'
# employee_age = 28
# employee_info = full_name + ' is ' + str(employee_age) + ' years old'
# print(employee_info)    # John Doe is 28 years old
# experience_years = 5
# experience_info = 'Experience: ' + str(experience_years) + ' years'
# print(experience_info)  # Experience: 5 years


# -----------------------------------------------------------------------------
#  Step 13
# -----------------------------------------------------------------------------
# Concatenating many strings with + and converting numbers with str() can
# get messy and hard to read. Python 3.6 introduced f-strings to solve this.
# By adding the letter f before the opening quote, you can put variables and
# expressions inside replacement fields, marked by curly braces {}. For
# example:
#
#     name = 'John'
#     print(f'Hello {name}')  # Hello John
#
# Task: Create a variable employee_card and assign it an f-string that
# displays Employee: followed by a space and the value of the full_name
# variable.

# first_name = 'John'
# last_name = 'Doe'
# full_name = first_name + ' ' + last_name
# address = '123 Main Street'
# address += ', Apartment 4B'
# employee_age = 28
# employee_info = full_name + ' is ' + str(employee_age) + ' years old'
# print(employee_info)
# experience_years = 5
# experience_info = 'Experience: ' + str(experience_years) + ' years'
# print(experience_info)
# employee_card = f'Employee: {full_name}'


# -----------------------------------------------------------------------------
#  Step 14
# -----------------------------------------------------------------------------
# Currently, employee_card only shows the employee's name. Now you are going
# to add more information to it.
#
# Task: Update employee_card to include the employee's age. The final string
# should look like this:
#
#     Employee: [name] | Age: [age]
#
# Replace [name] with the employee's name and [age] with the employee's age.

# first_name = 'John'
# last_name = 'Doe'
# full_name = first_name + ' ' + last_name
# address = '123 Main Street'
# address += ', Apartment 4B'
# employee_age = 28
# employee_info = full_name + ' is ' + str(employee_age) + ' years old'
# print(employee_info)
# experience_years = 5
# experience_info = 'Experience: ' + str(experience_years) + ' years'
# print(experience_info)
# employee_card = f'Employee: {full_name} | Age: {employee_age}'
# print(employee_card)  # Employee: John Doe | Age: 28


# -----------------------------------------------------------------------------
#  Step 15
# -----------------------------------------------------------------------------
# Now it's time to add the final details to the card.
#
# Task: Create a variable named position and assign it the string
# Data Analyst, and a variable named salary and assign it the integer 75000.
# Then update your employee_card f-string to include the position and
# salary. It should follow this exact format:
#
#     Employee: [full_name] | Age: [employee_age] | Position: [position] | Salary: $[salary]
#
# Replace the placeholders with the corresponding variables. Finally, print
# employee_card to see the result.

# first_name = 'John'
# last_name = 'Doe'
# full_name = first_name + ' ' + last_name
# address = '123 Main Street'
# address += ', Apartment 4B'
# employee_age = 28
# employee_info = full_name + ' is ' + str(employee_age) + ' years old'
# print(employee_info)
# experience_years = 5
# experience_info = 'Experience: ' + str(experience_years) + ' years'
# print(experience_info)
# position = 'Data Analyst'
# salary = 75000
# employee_card = f'Employee: {full_name} | Age: {employee_age} | Position: {position} | Salary: ${salary}'
# print(employee_card)
# # Employee: John Doe | Age: 28 | Position: Data Analyst | Salary: $75000


# -----------------------------------------------------------------------------
#  Step 16
# -----------------------------------------------------------------------------
# When working with strings, you often need to extract a specific portion of
# a string. This is called slicing. The syntax is string[start:stop], where:
#   - start is the index where the slice begins (inclusive)
#   - stop is the index where the slice ends (exclusive)
#
# For example:
#
#     text = 'Python'
#     print(text[0:2])  # Py
#
# Task: Define employee_code as 'DEV-2026-JD-001'. Then create a variable
# department and assign it the slice of employee_code from index 0 to 3.
# Finally, print department to the terminal.

# first_name = 'John'
# last_name = 'Doe'
# full_name = first_name + ' ' + last_name
# address = '123 Main Street'
# address += ', Apartment 4B'
# employee_age = 28
# employee_info = full_name + ' is ' + str(employee_age) + ' years old'
# print(employee_info)
# experience_years = 5
# experience_info = 'Experience: ' + str(experience_years) + ' years'
# print(experience_info)
# position = 'Data Analyst'
# salary = 75000
# employee_card = f'Employee: {full_name} | Age: {employee_age} | Position: {position} | Salary: ${salary}'
# print(employee_card)
# employee_code = 'DEV-2026-JD-001'
# department = employee_code[0:3]
# print(department)  # DEV


# -----------------------------------------------------------------------------
#  Step 17
# -----------------------------------------------------------------------------
# You can slice from any part of a string, not just the beginning, which is
# helpful in many cases.
#
# Task: Create a variable year_code and assign it the slice of employee_code
# from index 4 to 8. This will extract 2026. Then create a variable initials
# and assign it the slice of employee_code from index 9 to 11. This will
# extract JD. Finally, print both variables to the terminal.

# first_name = 'John'
# last_name = 'Doe'
# full_name = first_name + ' ' + last_name
# address = '123 Main Street'
# address += ', Apartment 4B'
# employee_age = 28
# employee_info = full_name + ' is ' + str(employee_age) + ' years old'
# print(employee_info)
# experience_years = 5
# experience_info = 'Experience: ' + str(experience_years) + ' years'
# print(experience_info)
# position = 'Data Analyst'
# salary = 75000
# employee_card = f'Employee: {full_name} | Age: {employee_age} | Position: {position} | Salary: ${salary}'
# print(employee_card)
# employee_code = 'DEV-2026-JD-001'
# department = employee_code[0:3]
# year_code = employee_code[4:8]
# initials = employee_code[9:11]
# print(department)  # DEV
# print(year_code)   # 2026
# print(initials)    # JD


# -----------------------------------------------------------------------------
#  Step 18
# -----------------------------------------------------------------------------
# You can also use negative numbers to slice from the end of a string. For
# example, -1 refers to the last character, -2 refers to the second-to-last
# character, and so on.
#
# To get the last three characters of a string, you can use string[-3:].
# Notice that the stop index is omitted after the colon. This means the slice
# continues all the way to the end of the string.
#
# Task: Create a variable named last_three and use negative indexing to
# extract the last three characters of employee_code, which represent the ID
# number. Finally, print last_three to the terminal.
#
# With that, the employee card workshop is complete!
#
# The final solution below is left uncommented so you can run this file.

first_name = 'John'
last_name = 'Doe'
full_name = first_name + ' ' + last_name
address = '123 Main Street'
address += ', Apartment 4B'
employee_age = 28
employee_info = full_name + ' is ' + str(employee_age) + ' years old'
print(employee_info)    # John Doe is 28 years old

experience_years = 5
experience_info = 'Experience: ' + str(experience_years) + ' years'
print(experience_info)  # Experience: 5 years

position = 'Data Analyst'
salary = 75000
employee_card = f'Employee: {full_name} | Age: {employee_age} | Position: {position} | Salary: ${salary}'
print(employee_card)
# Employee: John Doe | Age: 28 | Position: Data Analyst | Salary: $75000

employee_code = 'DEV-2026-JD-001'
department = employee_code[0:3]
year_code = employee_code[4:8]
initials = employee_code[9:11]
last_three = employee_code[-3:]
print(department)       # DEV
print(year_code)        # 2026
print(initials)         # JD
print(last_three)       # 001
