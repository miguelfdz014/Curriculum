# =============================================================================
#  How Does the print() Function Work?
# =============================================================================
#
# The terminal is the area where you can see text output from a program.
# Python includes print() as a built-in function, which means you can use it
# without defining it yourself. The print() function sends text and other
# values to the terminal. Let's take a closer look at how it works.


# -----------------------------------------------------------------------------
#  Printing a String
# -----------------------------------------------------------------------------
# A common first program displays "Hello World!" in the terminal. You can
# write this program in Python with the print() function.
#
# To do that, put the string "Hello World!" between the opening and closing
# parentheses you use to call the print() function:

# print("Hello World!")  # Hello World!

# Remember that strings are sequences of characters surrounded by either
# single (') or double (") quotation marks.


# -----------------------------------------------------------------------------
#  Printing Multiple Values
# -----------------------------------------------------------------------------
# In the print('Hello World!') example, the string 'Hello World!' is an
# argument passed to the print() function. You can also use print() to show
# multiple values, or arguments, at once by separating them with commas:

# print("My favorite colors are", "blue", "green", "red")
# Output: My favorite colors are blue green red

# Python automatically adds a space between each item when you separate them
# with commas. This is helpful when you want to print several pieces of
# information together.


# =============================================================================
#  Review Questions
# =============================================================================

# Q1: Why does the following code print all the values on the same line, with
#     spaces?
#         print('My favorite colors are', 'blue', 'green', 'red')
# A:  Because separating values with commas in print() adds spaces between
#     them.

# Q2: What would the output of the following code be?
#         print('Hello', 'world!')
# A:  Hello world!

# Q3: What is the purpose of the quotation marks around Hello world! in the
#     following code?
#         print('Hello world!')
# A:  They define a string to be printed by the print() function.


# =============================================================================
#  Mini Program: Mini Receipt
# =============================================================================
# This program prints a small coffee shop receipt. It proves that print() can
# show one value or several, and that commas add the spaces for you.
#
# The code below is left uncommented so you can run this file.

# One argument: a single string.
print('COFFEE SHOP')  # COFFEE SHOP

# Single and double quotes work the same way.
print("-----------")  # -----------

# Several arguments: Python adds a space between each one.
print('Coffee', 3, 'dollars')  # Coffee 3 dollars
print('Muffin', 2, 'dollars')  # Muffin 2 dollars

# Without quotes, Python does the math first and prints the result.
print('Total', 3 + 2, 'dollars')  # Total 5 dollars

# With quotes, it is only text, so Python prints it exactly as written.
print('Total', '3 + 2', 'dollars')  # Total 3 + 2 dollars
