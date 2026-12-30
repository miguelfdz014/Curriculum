# =============================================================================
#  How Do Conditional Statements and Comparison Operators Work?
# =============================================================================
#
# Conditional statements, or conditionals, let you control the flow of your
# program based on whether certain conditions are true or false.
#
# But before we get into all that, let's go over the basic building blocks of
# conditional statements, starting with comparison operators.


# -----------------------------------------------------------------------------
#  Comparison Operators
# -----------------------------------------------------------------------------
# Comparison operators let you compare two or more values and return a
# boolean value. In a previous lesson you learned that booleans are one of the
# data types in Python and can only be True or False.
#
# Here is a table with the comparison operators in Python:
#
#  Operator  Name                   Description
#  --------  ---------------------  ------------------------------------------
#  ==        Equal                  Checks if two values are equal
#  !=        Not equal              Checks if two values are not equal
#  >         Greater than           Checks if the value on the left is greater
#                                   than the value on the right
#  <         Less than              Checks if the value on the left is less
#                                   than the value on the right
#  >=        Greater than or equal  Checks if the value on the left is greater
#                                   than or equal to the value on the right
#  <=        Less than or equal     Checks if the value on the left is less
#                                   than or equal to the value on the right


# -----------------------------------------------------------------------------
#  Using Comparison Operators
# -----------------------------------------------------------------------------
# Here are some expressions that evaluate to True or False:

# print(3 > 4)   # False
# print(3 < 4)   # True
# print(3 == 4)  # False
# print(4 == 4)  # True
# print(3 != 4)  # True
# print(3 >= 4)  # False
# print(3 <= 4)  # True


# -----------------------------------------------------------------------------
#  Using if Statements
# -----------------------------------------------------------------------------
# These operators can be used in conditionals to compare values and run
# certain code based on whether the condition evaluates to True or False.
#
# In Python, the most basic conditional is the if statement. Here is the
# basic syntax:

# if condition:
#     pass  # Code to execute if condition is True

# - if statements start with the if keyword.
# - condition is an expression, followed by a colon (:).
# - The body of the if statement is a code block: a group of statements that
#   belong together.
#
# Spaces at the beginning of a line are called indentation. In Python,
# indentation determines which statements belong to a code block.
#
# In the example above, the body of the if statement contains a pass
# statement. When a pass statement is executed, nothing happens. This special
# keyword can be used as a placeholder for future code, and it is useful when
# empty code blocks are not allowed.
#
# The code in the body of the if statement runs only when Python treats the
# condition as true. The comparisons shown here return True or False. In the
# next lesson you will learn how Python treats other values in conditions.
# For example:

# age = 18
#
# if age >= 18:
#     print("You are an adult")  # You are an adult

# The four spaces before print("You are an adult") indent that line and place
# it inside the if block.


# -----------------------------------------------------------------------------
#  Indentation Errors
# -----------------------------------------------------------------------------
# The following code would raise an IndentationError, which is Python's way
# of signaling that indentation is required at that point in the code:

# age = 18
#
# if age >= 18:
# print("You are an adult")
# # IndentationError: expected an indented block after 'if' statement on
# # line 3

# Though you can use any number of spaces (as long as you are consistent) for
# each level of indentation, the Python style guide recommends four spaces.
#
# Blocks are also found in loops and functions, which you will learn about in
# future lessons.
#
# Going back to our example, if age is anything less than 18, nothing is
# printed in the terminal:

# age = 12
#
# if age >= 18:
#     print("You are an adult")  # Nothing shows up in the terminal


# -----------------------------------------------------------------------------
#  Adding an else Clause
# -----------------------------------------------------------------------------
# But what if you also want to print something if age is less than 18?
# That's where the else clause comes in. The else clause runs when the if
# condition is false. Here is the syntax for an if...else statement:

# if condition:
#     pass  # Code to execute if condition is True
# else:
#     pass  # Code to execute if condition is False

# For example:

# age = 12
#
# if age >= 18:
#     print("You are an adult")
# else:
#     print("You are not an adult yet")  # You are not an adult yet

# Note that you cannot place any unindented statement between the if block
# and the else clause. The following code would raise a SyntaxError:

# age = 12
#
# if age >= 18:
#     print("You are an adult")
# print("Almost there!")
# else:  # SyntaxError: invalid syntax
#     print("You are not an adult yet")


# -----------------------------------------------------------------------------
#  Adding elif Clauses
# -----------------------------------------------------------------------------
# There might be situations in which you want to account for multiple
# conditions. To do that, Python lets you extend your if statement with the
# elif (else if) keyword:

# if condition1:
#     pass  # Code to execute if condition1 is True
# elif condition2:
#     pass  # Code to execute if condition1 is False and condition2 is True
# else:
#     pass  # Code to execute if all conditions are False

# For example:

# age = 12
#
# if age >= 18:
#     print("You are an adult")
# elif age >= 13:
#     print("You are a teenager")
# else:
#     print("You are a child")  # You are a child

# Note that you can use as many elif clauses as you want:

# age = 2
#
# if age >= 65:
#     print("You are a senior citizen")
# elif age >= 30:
#     print("You are an adult in your prime")
# elif age >= 18:
#     print("You are a young adult")
# elif age >= 13:
#     print("You are a teenager")
# else:
#     print("You are a toddler or an infant")  # You are a toddler or an infant


# -----------------------------------------------------------------------------
#  Summary
# -----------------------------------------------------------------------------
# Now that you understand how comparison operators and conditional statements
# work in Python, you can start writing programs that make decisions based on
# logic and input. Whether you are comparing values or branching through
# multiple conditions, these tools are the foundation for writing flexible,
# responsive code.


# =============================================================================
#  Review Questions
# =============================================================================

# Q1: What do comparison operators do?
# A:  They compare two values and return a boolean value.

# Q2: What will the following code print?
#
#     age = 12
#
#     if age >= 18:
#         print("You are an adult")
#     elif age >= 13:
#         print("You are a teenager")
#     else:
#         print("You are a child")
#
# A:  You are a child

# Q3: What will the expression 3 >= 4 evaluate to?
# A:  False


# =============================================================================
#  Mini Program: Movie Ticket Price
# =============================================================================
# This program picks a ticket price based on age. It proves that comparisons
# give True or False, and that Python runs only the first block whose
# condition is true.
#
# The code below is left uncommented so you can run this file.
# Try changing age to 2, 30 or 70 and run it again.

age = 12
print('Age:', age)  # Age: 12

# Comparisons on their own just answer True or False.
print('Younger than 13?', age < 13)   # Younger than 13? True
print('Exactly 13?', age == 13)       # Exactly 13? False
print('65 or older?', age >= 65)      # 65 or older? False

# Python checks from top to bottom and stops at the first true condition.
# 12 is also less than 65, but the "Child" block already ran, so the elif
# below it is skipped.
if age < 3:
    print('Toddler: free')
elif age < 13:
    print('Child ticket: 5 dollars')  # Child ticket: 5 dollars
elif age < 65:
    print('Adult ticket: 10 dollars')
else:
    print('Senior ticket: 7 dollars')

# This line is not indented, so it is outside the if and always runs.
print('Enjoy the movie!')  # Enjoy the movie!
