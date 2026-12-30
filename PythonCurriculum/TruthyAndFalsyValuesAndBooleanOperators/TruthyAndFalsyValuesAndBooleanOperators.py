# =============================================================================
#  What Are Truthy and Falsy Values, and How Do Boolean Operators and
#  Short-Circuiting Work?
# =============================================================================
#
# In the previous lesson you learned how to use comparison operators and
# conditional statements to control the flow of your programs.
#
# While those are very powerful, you will often run into situations where you
# need to compare multiple values at once. This can lead to nested
# conditional statements. For example:

# is_citizen = True
# age = 25
#
# if is_citizen:
#     if age >= 18:
#         print('You are eligible to vote')  # You are eligible to vote
#     else:
#         print('You are not eligible to vote')
# else:
#     print('You are not eligible to vote')

# The example above first checks if is_citizen is True. If so, it goes to the
# nested if statement and checks if age is greater than or equal to 18. Since
# age is greater than or equal to 18, the message printed to the terminal is
# "You are eligible to vote". If is_citizen were False, the message printed
# to the terminal would have been "You are not eligible to vote".
#
# If you are working with more complex conditional statements, you can use
# Python's and, or and not operators. But before we dive into those
# operators, let's take a look at what truthy and falsy values are.


# -----------------------------------------------------------------------------
#  Truthy and Falsy Values
# -----------------------------------------------------------------------------
# In Python, every value has an inherent boolean value, or a built-in sense of
# whether it should be treated as True or False in a logical context.
#
# Many values are considered truthy, meaning they are treated as True in a
# logical context. Others are falsy, meaning they evaluate to False.
#
# Here are a few falsy values:
#
#   - False
#   - The integer 0
#   - The float 0.0
#   - Empty strings ""
#
# Other values, such as non-zero numbers and non-empty strings, are truthy.


# -----------------------------------------------------------------------------
#  Checking Values With bool()
# -----------------------------------------------------------------------------
# If you want to check whether a value is truthy or falsy, you can use the
# built-in bool() function. It explicitly converts a value to its boolean
# equivalent and returns True for truthy values and False for falsy values.
# Here are a few examples:

# print(bool(False))    # False
# print(bool(0))        # False
# print(bool(''))       # False
#
# print(bool(True))     # True
# print(bool(1))        # True
# print(bool('Hello'))  # True


# -----------------------------------------------------------------------------
#  Boolean Operators
# -----------------------------------------------------------------------------
# Now that you understand truthy and falsy values, we can take a look at
# boolean operators, which are also known as logical operators. They are
# special operators that let you combine multiple expressions to create more
# complex decision-making logic in your code.


# -----------------------------------------------------------------------------
#  The and Operator
# -----------------------------------------------------------------------------
# Let's first take a look at the and operator.
#
# The and operator takes two operands and returns the first operand if it is
# falsy. Otherwise, it returns the second operand. Both operands must be
# truthy for an and expression to result in a truthy value.
#
# Here is an example:

# is_citizen = True
# age = 25
#
# print(is_citizen and age)  # 25

# In the example above, the number 25 is printed to the terminal because the
# and operator evaluates the second operand when the first operand is True.
#
# The and operator is known as a short-circuit operator. Short-circuiting
# means Python checks values from left to right and stops as soon as it
# determines the final result.
#
# You will often use and within if statements to check if multiple conditions
# are met. Here's how you can refactor the earlier example to use the and
# operator instead of nested if statements:

# is_citizen = True
# age = 25
#
# if is_citizen and age >= 18:
#     print('You are eligible to vote')  # You are eligible to vote
# else:
#     print('You are not eligible to vote')

# In the example above, is_citizen is True and age >= 18 evaluates to True.
# Since both operands of the and operator are truthy, the condition
# is_citizen and age >= 18 evaluates to True, and the print call in the if
# block is executed.


# -----------------------------------------------------------------------------
#  The or Operator
# -----------------------------------------------------------------------------
# Now let's take a look at the or operator. This operator returns the first
# operand if it is truthy. Otherwise, it returns the second operand.
#
# An or expression results in a truthy value if at least one operand is
# truthy. The or operator is also a short-circuit operator. Here is an
# example:

# age = 19
# is_employed = False
#
# print(age or is_employed)  # 19

# The code above prints the number 19 because the first operand, age, is
# truthy.
#
# If you need to check whether at least one expression is truthy, you can use
# the or operator in a conditional like this:

# age = 19
# is_student = True
#
# if age < 18 or is_student:
#     print('You are eligible for a student discount')
#     # You are eligible for a student discount
# else:
#     print('You are not eligible for a student discount')

# In this case, age < 18 is False, but is_student is True. Since at least one
# condition is True, the entire or expression evaluates to True and the
# discount message in the if block is printed.


# -----------------------------------------------------------------------------
#  The not Operator
# -----------------------------------------------------------------------------
# The last operator we will look at is the not operator. It takes a single
# operand and inverts its boolean value. It converts truthy values to False
# and falsy values to True. Unlike the previous operators we looked at, not
# always returns True or False.
#
# Here are a few examples:

# print(not '')       # True, because an empty string is falsy
# print(not 'Hello')  # False, because a non-empty string is truthy
# print(not 0)        # True, because 0 is falsy
# print(not 1)        # False, because 1 is truthy
# print(not False)    # True, because False is falsy
# print(not True)     # False, because True is truthy

# It is common to use the not operator in conditionals to check whether a
# value is falsy, like this:

# is_admin = False
#
# if not is_admin:
#     print('Access denied for non-administrators.')
#     # Access denied for non-administrators.
# else:
#     print('Welcome Administrator!')

# Since is_admin is False, not is_admin evaluates to True. Therefore, the
# message "Access denied for non-administrators." is printed.
#
# Now that you understand truthy and falsy values, the and, or and not
# operators, and how short-circuiting works, you can write more flexible and
# readable conditional logic.


# =============================================================================
#  Review Questions
# =============================================================================

# Q1: What will the following code print?
#
#     age = 20
#     has_ticket = True
#
#     if age >= 18 and has_ticket:
#         print("You can watch the movie.")
#     else:
#         print("You can't watch the movie.")
#
# A:  You can watch the movie.

# Q2: Which of the following is NOT considered a falsy value in Python?
# A:  "False" (a non-empty string, so it is truthy).

# Q3: What happens when Python evaluates the expression x or y?
# A:  If x is truthy, it returns x and skips evaluating y. Otherwise, it
#     returns y.


# =============================================================================
#  Mini Program: Club Door Check
# =============================================================================
# This program decides who can enter a club. It proves which values count as
# true or false, how and, or and not work, and that Python stops early
# (short-circuiting) when it already knows the answer.
#
# The code below is left uncommented so you can run this file.

guest_name = ''  # An empty string is falsy
age = 20         # A number other than zero is truthy
has_ticket = False
is_vip = True

# bool() shows how Python sees each value.
print('Is the name truthy?', bool(guest_name))  # Is the name truthy? False
print('Is the age truthy?', bool(age))          # Is the age truthy? True

# or returns the first truthy value, so it can fill in a missing name.
print('Hello,', guest_name or 'Guest')  # Hello, Guest

# and needs both sides to be true. or needs only one. The parentheses make
# Python check the "or" part first.
if age >= 18 and (has_ticket or is_vip):
    print('You can come in')  # You can come in
else:
    print('Sorry, not tonight')

# not flips the value: not False is True.
if not has_ticket:
    print('VIP guests need no ticket')  # VIP guests need no ticket

# Short-circuit proof: 10 / 0 normally crashes the program. Here it never
# runs, because 0 is falsy and "and" stops right there.
print('Short-circuit:', 0 and 10 / 0)  # Short-circuit: 0
