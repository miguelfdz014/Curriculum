# =============================================================================
#  How Do the type() and isinstance() Functions Work?
# =============================================================================
#
# In the prior lessons, you learned about common data types in Python,
# including the string, integer, and float types. As you build out your
# programs, you will need to know how to view the type of a variable.


# -----------------------------------------------------------------------------
#  type()
# -----------------------------------------------------------------------------
# Here is an example variable:

# developer = 'Devin'

# To see what type `developer` is, you can use the type() function like this:

# print(type(developer))  # <class 'str'>

# The output <class 'str'> means that `developer` is a string.
#
# Here are the data types you have learned so far, along with what type()
# prints for each one:

# my_integer_var = 10
# print(type(my_integer_var))  # <class 'int'>

# my_float_var = 4.50
# print(type(my_float_var))  # <class 'float'>

# my_string_var = 'hello'
# print(type(my_string_var))  # <class 'str'>

# my_boolean_var = True
# print(type(my_boolean_var))  # <class 'bool'>


# -----------------------------------------------------------------------------
#  isinstance()
# -----------------------------------------------------------------------------
# There will be times when you need to verify that a variable is a specific
# type before performing operations on it. This is where the isinstance()
# function comes in handy.
#
# Here is an example variable with a string assigned to it:

# account_balance = '12'

# If you try to perform a mathematical operation like division using the
# `account_balance` variable, you will get an error:

# account_balance = '12'
# account_balance / 2
#
# Traceback (most recent call last):
#   File "<stdin>", line 1, in <module>
# TypeError: unsupported operand type(s) for /: 'str' and 'int'

# To see whether `account_balance` is an integer, you can check using
# isinstance():

# print(isinstance(account_balance, int))  # False

# Note: the original lesson wrote `isinstance(account_balance, int)` without
# print(), so nothing showed up in the terminal. Wrapping it in print()
# displays the result.

# The built-in isinstance() function lets you check whether a variable
# matches a specific data type. It takes a value and the type you want to
# check it against, then returns a boolean. In this case, since
# `account_balance` is a string, it returns False.


# -----------------------------------------------------------------------------
#  Checking Multiple Types at Once
# -----------------------------------------------------------------------------
# isinstance() also lets you check for multiple types at once by passing a
# tuple of types. Here is an example checking whether the balance is an int
# or a float:

# account_balance = 12
# print(isinstance(account_balance, (int, float)))  # True

# In this example, `account_balance` is an integer, so isinstance() returns
# True. If it were 12.0, isinstance() would still return True, because you
# are checking for integers OR floats.
#
# In future workshops and labs, you will use type() and isinstance() to make
# sure your variables contain the correct data types before performing
# operations on them.


# =============================================================================
#  Review Questions
# =============================================================================

# Q1: What will be the output of the following code?
#         developer = 'Devin'
#         print(type(developer))
# A:  <class 'str'>

# Q2: Which function is used to check whether a variable is a specific type?
# A:  isinstance()

# Q3: What will be returned in this use of the isinstance() function?
#         account_balance = 12
#         isinstance(account_balance, (int, float))
# A:  True


# =============================================================================
#  Mini Program: Type Inspector
# =============================================================================
# This program inspects two values that look almost the same: '12' and 12.
# It proves that the quotation marks change the type, and that isinstance()
# answers with True or False.
#
# The code below is left uncommented so you can run this file.

text_balance = '12'  # Quotes make this a string
real_balance = 12    # No quotes, so this is an integer

# type() tells you which type a value has.
print(type(text_balance))  # <class 'str'>
print(type(real_balance))  # <class 'int'>

# isinstance() asks a yes-or-no question: "is this value an int?"
print('Is text_balance an int?', isinstance(text_balance, int))
# Is text_balance an int? False
print('Is real_balance an int?', isinstance(real_balance, int))
# Is real_balance an int? True

# Put several types inside parentheses (a tuple) to accept any of them.
price = 12.0
print('Is price a number?', isinstance(price, (int, float)))
# Is price a number? True

# real_balance is a number, so it is safe to do math with it.
print('Half of the balance:', real_balance / 2)  # Half of the balance: 6.0
