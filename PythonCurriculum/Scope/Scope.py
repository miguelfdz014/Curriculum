# =============================================================================
#  What Is Scope in Python and How Does It Work?
# =============================================================================
#
# Scope determines where you can use a variable in your code. Python has
# additional scope rules, but for now focus on local and global scope.


# -----------------------------------------------------------------------------
#  Local and Global Scope
# -----------------------------------------------------------------------------
# A variable created inside a function has local scope: you can only use it
# inside that function. Function parameters are local variables too. A
# variable created outside any function has global scope.
#
# Here is an example of local and global scope:

# tax_rate = 0.1
#
# def calculate_tax(price):
#     tax = price * tax_rate
#     return tax
#
# print(calculate_tax(50))  # 5.0
# print(tax_rate)           # 0.1
# print(tax)                # NameError: name 'tax' is not defined

# The tax_rate variable is global because it is created outside the function.
# The calculate_tax function can read it, and the second print() call reads
# it too.
#
# The price parameter and the tax variable are local to calculate_tax. They
# are available while that function runs, but not outside it. The last
# print() call raises a NameError because tax is not defined in the global
# scope.
#
# Note: A function can read a global variable, but assigning to a name
# anywhere inside a function makes that name local for the whole function.
# So this does not update the global tax_rate. It raises an error instead:

# tax_rate = 0.1
#
# def raise_rate():
#     tax_rate = tax_rate + 0.1
#
# raise_rate()  # UnboundLocalError: cannot access local variable 'tax_rate'

# To change a global variable from inside a function, declare it with the
# global keyword first:

# tax_rate = 0.1
#
# def raise_rate():
#     global tax_rate
#     tax_rate = tax_rate + 0.1
#
# raise_rate()
# print(tax_rate)  # 0.2


# -----------------------------------------------------------------------------
#  Passing Arguments by Assignment
# -----------------------------------------------------------------------------
# Python passes arguments by assignment. When you call a function, each
# parameter becomes a local name that initially refers to the object supplied
# as its argument. Python does not automatically copy that object.
#
# Reassigning a parameter makes that local name refer to a different object.
# It does not change the variable you passed to the function:

# def double_number(number):
#     number = number * 2
#     print(number)  # 20
#
# original = 10
# double_number(original)
# print(original)    # 10

# When double_number(original) is called, both number and original initially
# refer to the integer 10. The assignment number = number * 2 makes the local
# parameter number refer to 20. The variable original still refers to 10, so
# printing it after the function call shows that its value has not changed.
#
# Note: Because Python does not copy the object, a function can change an
# object that can be modified in place, such as a list. Changing the list
# (instead of reassigning the parameter) affects the original variable too:

# def add_item(items):
#     items.append(4)
#
# numbers = [1, 2, 3]
# add_item(numbers)
# print(numbers)  # [1, 2, 3, 4]

# Both items and numbers refer to the same list, so the change shows up
# through either name.


# =============================================================================
#  Review Questions
# =============================================================================

# Q1: Where can you use a local variable?
# A:  Only inside the function where it was created.

# Q2: Which variable in the following code has global scope?
#
#     discount = 0.2
#
#     def apply_discount(price):
#         amount = price * discount
#         return price - amount
#
# A:  discount, because it is created outside the function. price and amount
#     are local to apply_discount.

# Q3: What happens when the last line of this code runs?
#
#     def greet():
#         message = 'Hello!'
#         print(message)
#
#     greet()
#     print(message)
#
# A:  It raises a NameError, because message is local to greet() and does not
#     exist outside it.


# =============================================================================
#  Mini Program: Shop Till
# =============================================================================
# This program runs a small shop till. It proves the difference between local
# and global variables, and what a function can and cannot change.
#
# The code below is left uncommented so you can run this file.

total_sales = 0  # Global: created outside every function


def add_sale(price):
    global total_sales  # Permission to change the global variable
    tax = price * 0.1   # Local: exists only while this function runs
    total_sales = total_sales + price + tax


def discount(price):
    price = price - 5  # Changes only the local name, not the original
    print('Price inside:', price)


def add_item(basket):
    basket.append('milk')  # Changes the list itself, so everyone sees it


# The function updates the global variable: 50 + 5 of tax.
add_sale(50)
print('Total sales:', total_sales)  # Total sales: 55.0

# print(tax)  # NameError: tax is local to add_sale(), so it is gone

# Reassigning a parameter does not touch the variable we passed in.
shirt_price = 20
discount(shirt_price)                # Price inside: 15
print('Price outside:', shirt_price)  # Price outside: 20

# Changing a list in place does affect the original.
my_basket = ['bread']
add_item(my_basket)
print('Basket:', my_basket)  # Basket: ['bread', 'milk']
