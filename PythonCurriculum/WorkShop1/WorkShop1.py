# =============================================================================
#  Workshop 1: Build a Report Card with Python Data Types
# =============================================================================


# -----------------------------------------------------------------------------
#  Step 1
# -----------------------------------------------------------------------------
# In this workshop, you will practice Python data types by creating data for
# a simple report card. As you learned in previous lessons, variables are
# assigned like this:

# greeting = 'Hello World'

# In the example above, the variable `greeting` holds a string, which is a
# sequence of characters surrounded by quotes.
#
# Create a variable called `name` and assign it the string Alice. Remember to
# surround the value with either single or double quotes, as shown in the
# example.
#
# Important: Python uses indentation (the spaces at the beginning of a line)
# to organize code. For this workshop, make sure there are no extra spaces at
# the start of each line of code. Extra spaces will cause an IndentationError
# and prevent your code from running.

# name = 'Alice'


# -----------------------------------------------------------------------------
#  Step 2
# -----------------------------------------------------------------------------
# You can print the value of a variable using the print() function.
#
# Example code:

# greeting = 'Hello World'
# print(greeting)  # Hello World

# You will learn more about functions in upcoming lessons. For now, know that
# a function is a reusable block of code that can be called (or invoked) to
# run its code, and arguments can be passed to it.
#
# In the example above, print(greeting) is a function call, and `greeting` is
# the argument of the function.
#
# Following the example, print the `name` variable. Check the output in the
# terminal.

# name = 'Alice'
# print(name)                           # Alice


# -----------------------------------------------------------------------------
#  Step 3
# -----------------------------------------------------------------------------
# You should now see the student's name printed in the terminal.
#
# Python provides a function named type() that you can use to check the type
# of a value.
#
# Example code:

# platform = 'freeCodeCamp'
# print(type(platform))  # <class 'str'>

# In the example above, the output <class 'str'> means that the variable
# passed to type() is a string.
#
# Use type() with `name` as its argument and print the output, like the
# example. The terminal should show that `name` is of type str (string).

# name = 'Alice'
# print(name)                           # Alice
# print(type(name))                     # <class 'str'>


# -----------------------------------------------------------------------------
#  Step 4
# -----------------------------------------------------------------------------
# Next, add the student's enrollment status to the report card data. This can
# be represented with a boolean value.
#
# Boolean values represent a yes-or-no condition, and they are often used to
# make decisions in code. There are only two boolean values: True and False.
#
# Declare a variable named `is_student` and assign it the value True.

# name = 'Alice'
# print(name)                           # Alice
# print(type(name))                     # <class 'str'>
# is_student = True


# -----------------------------------------------------------------------------
#  Step 5
# -----------------------------------------------------------------------------
# The print() function can display more than one value at a time. Separate
# the values with a comma (,) to print them on the same line.
#
# Example code:

# subject = 'Python'
# print(subject, type(subject))  # Python <class 'str'>

# Print both `is_student` and type(is_student) on the same line using a
# comma, as shown in the example. The terminal should show the value of
# `is_student` and its type, bool (boolean).

# name = 'Alice'
# print(name)                           # Alice
# print(type(name))                     # <class 'str'>
#
# is_student = True
# print(is_student, type(is_student))   # True <class 'bool'>


# -----------------------------------------------------------------------------
#  Step 6
# -----------------------------------------------------------------------------
# The student's name should follow the same format as the other details.
#
# Remove the earlier outputs of the `name` variable. Then print `name` and
# type(name) together on one line, separated by a comma, like the previous
# step.

# name = 'Alice'
# is_student = True
#
# print(name, type(name))               # Alice <class 'str'>
# print(is_student, type(is_student))   # True <class 'bool'>


# -----------------------------------------------------------------------------
#  Step 7
# -----------------------------------------------------------------------------
# Now add the student's age to the report card data. For that, you'll use an
# integer, one of the numeric data types in Python.
#
# Declare a variable named `age` and assign it the integer value 20. Then
# print the value and data type of `age` together, separated by a comma. The
# terminal should show the value of `age` and its type, int (integer).

# name = 'Alice'
# is_student = True
# age = 20
#
# print(name, type(name))               # Alice <class 'str'>
# print(is_student, type(is_student))   # True <class 'bool'>
# print(age, type(age))                 # 20 <class 'int'>


# -----------------------------------------------------------------------------
#  Step 8
# -----------------------------------------------------------------------------
# Now add the student's score. Declare a variable named `score` and assign it
# the value 80.5.
#
# Although both `age` and `score` are numbers, they may not be the same kind.
# Python provides a function called isinstance() to check this.
#
# Example code:

# x = 10
# print(isinstance(x, int))  # True

# Use isinstance() to check whether `score` is an int, and print the result
# to the terminal, as shown in the example above.

# name = 'Alice'
# is_student = True
# age = 20
# score = 80.5
#
# print(name, type(name))               # Alice <class 'str'>
# print(is_student, type(is_student))   # True <class 'bool'>
# print(age, type(age))                 # 20 <class 'int'>
# print(isinstance(score, int))         # False


# -----------------------------------------------------------------------------
#  Step 9
# -----------------------------------------------------------------------------
# The output is False, which shows that `score` is not an int.
#
# Another common kind of number in Python is float, which represents a number
# with decimals. Replace int with float in the existing isinstance() call to
# confirm this.

# name = 'Alice'
# is_student = True
# age = 20
# score = 80.5
#
# print(name, type(name))               # Alice <class 'str'>
# print(is_student, type(is_student))   # True <class 'bool'>
# print(age, type(age))                 # 20 <class 'int'>
# print(isinstance(score, float))       # True


# -----------------------------------------------------------------------------
#  Step 10
# -----------------------------------------------------------------------------
# The output is True, confirming that `score` is a float.
#
# To complete the report card, print the `score` value along with its data
# type using a single print() statement.
#
# With that, the report card workshop is complete!
#
# The final solution below is left uncommented so you can run this file.

name = 'Alice'
is_student = True
age = 20
score = 80.5

print(name, type(name))                 # Alice <class 'str'>
print(is_student, type(is_student))     # True <class 'bool'>
print(age, type(age))                   # 20 <class 'int'>
print(isinstance(score, float))         # True
print(score, type(score))               # 80.5 <class 'float'>
