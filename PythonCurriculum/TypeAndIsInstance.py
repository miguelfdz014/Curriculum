#How do the type() and isinstance() Functions Work?

#In the prior lessons you learned about common data types in Python, including the string, integer, and float types.
#As you build out your programs, you will need to learn how to view the type of a variable.

#Here is an example variable:

developer = 'Devin'

#To see what type developer is, you can use the type() function like this:

developer = 'Devin'

print(type(developer)) #<class 'str'>

#The output of <class 'str'> means that developer is a string type.

#Here are the data types you have learned so far, along with what the type() function prints for each one:

my_integer_var = 10
print(type(my_integer_var)) # <class 'int'>

my_float_var = 4.50
print(type(my_float_var)) # <class 'float'>

my_string_var = 'hello'
print(type(my_string_var)) # <class 'str'>

my_boolean_var = True
print(type(my_boolean_var)) # <class 'bool'>

#There will be times in your program when you need to verify that a particular variable is a specific type before performing operations on it.
#This is where the isinstance() function comes in handy.

#Here is an example variable with a string assigned to it:
account_balance = '12'

#If you try to perform a mathematical operation like division using the account_balance
#variable, then you will receive an error message.

# account_balance = '12'
#
# account_balance / 2
#
# Traceback (most recent call last):
#   File "<stdin>", line 1, in <module>
# TypeError: unsupported operand type(s) for /: 'str' and 'int'

#To see if account_balance is an integer, you can check using the isinstance() function like this:

#Claude Code Fix
print(isinstance(account_balance, int)) #False

#Original Lesson
#isinstance(account_balance, int) # False (Was missing print)

#The built-in isinstance() function lets you check if a variable matches a specific data type. It takes a value and the type
#you want to check it against, then returns a boolean. In this case, since account_balance is a string, it will return False.

#The isinstance() function also allows you to check for multiple types at once.

#Here is an example checking if account_balance is an int or float:

AccountBalance = 12

# isinstance(account_balance, (int, float)) #True
print(isinstance(AccountBalance, (int, float))) #True

#In this example, AccountBalance is an integer, so isinstance() returns True. If AccountBalance were 12.0, isinstance() would still return
#True because you are checking for integers or floats.

#In future workshops and labs you will use the type() and isinstance() functions to ensure your variables contain the correct data types before performing
#operations on them.

#What will be the output for the following code?

#developer = 'Devin'

#print(type(developer))

# <class 'str'>

#Which of the following functions is used to check if a variable is a specific type?

# isinstance()

#What will be returned in this use of the isinstance() function?

# True
