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

developer = 'Devin'

# To see what type `developer` is, you can use the type() function like this:

print(type(developer))  # <class 'str'>

# The output <class 'str'> means that `developer` is a string.
#
# Here are the data types you have learned so far, along with what type()
# prints for each one:

my_integer_var = 10
print(type(my_integer_var))  # <class 'int'>

my_float_var = 4.50
print(type(my_float_var))  # <class 'float'>

my_string_var = 'hello'
print(type(my_string_var))  # <class 'str'>

my_boolean_var = True
print(type(my_boolean_var))  # <class 'bool'>


# -----------------------------------------------------------------------------
#  isinstance()
# -----------------------------------------------------------------------------
# There will be times when you need to verify that a variable is a specific
# type before performing operations on it. This is where the isinstance()
# function comes in handy.
#
# Here is an example variable with a string assigned to it:

account_balance = '12'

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

print(isinstance(account_balance, int))  # False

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

account_balance = 12
print(isinstance(account_balance, (int, float)))  # True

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

# Q: What will be the output of the following code?
#        developer = 'Devin'
#        print(type(developer))
# A: <class 'str'>

# Q: Which function is used to check whether a variable is a specific type?
# A: isinstance()

# Q: What will be returned in this use of the isinstance() function?
#        account_balance = 12
#        isinstance(account_balance, (int, float))
# A: True
