# =============================================================================
#  How Do You Declare Variables, and What Are the Naming Conventions?
# =============================================================================
#
# Variables let your program remember values so you can use them later. This
# lesson covers how to create them, the rules and conventions for naming them,
# and how to explain your code with comments.


# -----------------------------------------------------------------------------
#  Declaring Variables
# -----------------------------------------------------------------------------
# In Python, variables are like labeled boxes for storing and referencing data
# of different types. To create a variable, write its name on the left,
# followed by the assignment operator (=) and the value you want to store on
# the right.
#
# Here's an example of how to create `name` and `age` variables:

# name = "John Doe"
# age = 25

# In the example above, the variable `name` holds the value "John Doe". This
# value is a string, which is a series of characters used to represent text.
# Strings are written with single or double quotes, for example "hello" or
# 'hello'.


# -----------------------------------------------------------------------------
#  Naming Rules
# -----------------------------------------------------------------------------
# - Variable names can only start with a letter or an underscore (_), not a
#   number.
# - Variable names can only contain alphanumeric characters (A-Z, a-z, 0-9)
#   and underscores (_).
# - Variable names cannot be one of Python's reserved keywords, such as `if`,
#   `class`, or `def`.
#
# If you break any of these rules, your program will raise a SyntaxError.


# -----------------------------------------------------------------------------
#  Naming Conventions
# -----------------------------------------------------------------------------
# 1. Variable names should be lowercase, with words separated by underscores.
#    This is called snake case:

# my_variable_name = "Practice"

# 2. Use descriptive names for variables. For example, if you want to save a
#    user's age, `user_age` is better than `age` or an abbreviation like `ua`:

# user_age = 30

#    This way, you can easily communicate the purpose of a variable to other
#    team members (or to your future self) in a large codebase.
#
# 3. Avoid single-letter variable names. They are common in Python, but they
#    should be avoided because they communicate no purpose or meaning:

# x = 56  # What do you mean by x?


# -----------------------------------------------------------------------------
#  Writing Comments
# -----------------------------------------------------------------------------
# The pound symbol (#) and the text that follows it form a comment. Comments
# let you add notes and explanations to your code.
#
# In Python, comments start with a pound symbol (#), and the language ignores
# everything after the # symbol on that line.

# This is a single-line comment

# Multi-line comments can be created by using several single-line comments:

# This is a
# multi-line
# comment

# You can use comments to explain your code, leave reminders for yourself, or
# clarify why a line exists. Comments are especially helpful when you are
# learning or working in teams.
#
# However, you should avoid using comments to explain what your variable names
# mean. Instead, the names you choose should be descriptive, communicate what
# the variables are for, and follow the naming rules mentioned earlier to
# prevent syntax errors.


# =============================================================================
#  Review Questions
# =============================================================================

# Q1: Which of the following is the correct way to declare a variable in
#     Python?
# A:  age = 25

# Q2: Which of these is NOT a rule for naming variables?
# A:  "Variable names are case-sensitive." This statement is true (age and Age
#     are two different variables), but it describes how Python treats names,
#     not a rule you must follow when choosing one.

# Q3: Why should you avoid using single-letter variable names?
# A:  They do not communicate the purpose of the variable.


# =============================================================================
#  Mini Program: Player Profile
# =============================================================================
# This program stores a player's details in variables, then changes one of
# them. It proves that a variable remembers its value, that you can replace
# that value, and that variable names are case-sensitive.
#
# The code below is left uncommented so you can run this file.

# Create two variables with descriptive, snake_case names.
player_name = 'Nova'
player_level = 1

# print() shows values in the terminal. Without quotes, Python uses the value
# stored in the variable, not the variable's name.
print('Player:', player_name)  # Player: Nova
print('Level:', player_level)  # Level: 1

# Assigning again replaces the old value: the box now holds something new.
player_level = 2
print('New level:', player_level)  # New level: 2

# age and Age are two different variables, because capital letters matter.
# (Age breaks the snake_case convention. It is only here to prove the point.)
age = 25
Age = 40
print('age:', age)  # age: 25
print('Age:', Age)  # Age: 40

# print('This never runs')  <- Python ignores this line: it is a comment.
