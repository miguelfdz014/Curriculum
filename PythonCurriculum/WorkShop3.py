# =============================================================================
# Workshop 3 - Working with Methods
# =============================================================================


# -----------------------------------------------------------------------------
# Step 1
# -----------------------------------------------------------------------------
# In this workshop, you will practice working with methods.
#
# Task: Start by creating a variable named email and assigning it the string
# 'alice.johnson@company.com'.

# email = 'alice.johnson@company.com'


# -----------------------------------------------------------------------------
# Step 2
# -----------------------------------------------------------------------------
# Remember from a previous workshop that you can use an f-string to include a
# variable inside a string by writing an f before the opening quote and
# wrapping the variable in {}. Here is a reminder of how it works:
#
#     name = 'Alice'
#     print(f'Hello, {name}')  # Hello, Alice
#
# Task: Print email so that the output reads:
# Email: alice.johnson@company.com

# email = 'alice.johnson@company.com'
# print(f'Email: {email}')  # Email: alice.johnson@company.com


# -----------------------------------------------------------------------------
# Step 3
# -----------------------------------------------------------------------------
# Sometimes, you may want to find the position of a specific character inside
# a string. Python provides the built-in .find() method for this purpose. It
# returns an integer representing the index (position) of the first
# occurrence of the given substring. Here is an example:
#
#     text = 'hello'
#     print(text.find('e'))  # 1
#
# Task: Call the .find() method on email and pass it '@' to find the position
# of the at sign in the email string. Assign the result to a variable named
# at_position. Then print at_position so that the output reads:
# Position of @: 13

# email = 'alice.johnson@company.com'
# print(f'Email: {email}')                 # Email: alice.johnson@company.com
#
# at_position = email.find('@')
# print(f'Position of @: {at_position}')   # Position of @: 13


# -----------------------------------------------------------------------------
# Step 4
# -----------------------------------------------------------------------------
# Now that you know the position of @ in the email, you can extract the
# username, which is placed before the @ sign.
#
# In the previous workshop, you extracted a portion of a string using
# slicing. As a reminder, the syntax is:
#
#     text = 'hello world'
#     print(text[:5])  # hello
#
# Task: Use slicing on email to extract everything before at_position, and
# store the result in a variable named username so that the output reads:
# Username: alice.johnson

# email = 'alice.johnson@company.com'
# print(f'Email: {email}')                 # Email: alice.johnson@company.com
#
# at_position = email.find('@')
# print(f'Position of @: {at_position}')   # Position of @: 13
#
# username = email[:at_position]
# print(f'Username: {username}')           # Username: alice.johnson


# -----------------------------------------------------------------------------
# Step 5
# -----------------------------------------------------------------------------
# You can check whether a substring exists inside a string using the in
# keyword. It returns True if the substring exists and False otherwise. Here
# is an example:
#
#     sentence = 'I love Python'
#     print('Python' in sentence)  # True
#     print('Java' in sentence)    # False
#
# Task: Create a variable named has_at that checks if the character @ is in
# email. Then print has_at so that the output reads: Has @ symbol: True

# email = 'alice.johnson@company.com'
# print(f'Email: {email}')                 # Email: alice.johnson@company.com
#
# at_position = email.find('@')
# print(f'Position of @: {at_position}')   # Position of @: 13
#
# username = email[:at_position]
# print(f'Username: {username}')           # Username: alice.johnson
#
# has_at = '@' in email
# print(f'Has @ symbol: {has_at}')         # Has @ symbol: True


# -----------------------------------------------------------------------------
# Step 6
# -----------------------------------------------------------------------------
# Task: Create another variable named has_com that checks if .com is in
# email. Then print has_com so that the output reads: Has .com: True

# email = 'alice.johnson@company.com'
# print(f'Email: {email}')                 # Email: alice.johnson@company.com
#
# at_position = email.find('@')
# print(f'Position of @: {at_position}')   # Position of @: 13
#
# username = email[:at_position]
# print(f'Username: {username}')           # Username: alice.johnson
#
# has_at = '@' in email
# print(f'Has @ symbol: {has_at}')         # Has @ symbol: True
#
# has_com = '.com' in email
# print(f'Has .com: {has_com}')            # Has .com: True


# -----------------------------------------------------------------------------
# Step 7
# -----------------------------------------------------------------------------
# Real-world data is often messy, with extra spaces and inconsistent casing.
#
# Task: Create a variable named messy_name and assign it the string
# sARaH dAVis with two leading spaces and two trailing spaces.

# email = 'alice.johnson@company.com'
# print(f'Email: {email}')                 # Email: alice.johnson@company.com
#
# at_position = email.find('@')
# print(f'Position of @: {at_position}')   # Position of @: 13
#
# username = email[:at_position]
# print(f'Username: {username}')           # Username: alice.johnson
#
# has_at = '@' in email
# print(f'Has @ symbol: {has_at}')         # Has @ symbol: True
#
# has_com = '.com' in email
# print(f'Has .com: {has_com}')            # Has .com: True
#
# messy_name = '  sARaH dAVis  '


# -----------------------------------------------------------------------------
# Step 8
# -----------------------------------------------------------------------------
# Task: Print messy_name so that the output reads:
#
#     Original name: '  sARaH dAVis  '
#
# Include the single quotes around the name to make the leading and trailing
# spaces visible. You will clean this up in the coming steps.

# email = 'alice.johnson@company.com'
# print(f'Email: {email}')                 # Email: alice.johnson@company.com
#
# at_position = email.find('@')
# print(f'Position of @: {at_position}')   # Position of @: 13
#
# username = email[:at_position]
# print(f'Username: {username}')           # Username: alice.johnson
#
# has_at = '@' in email
# print(f'Has @ symbol: {has_at}')         # Has @ symbol: True
#
# has_com = '.com' in email
# print(f'Has .com: {has_com}')            # Has .com: True
#
# messy_name = '  sARaH dAVis  '
# print(f"Original name: '{messy_name}'")  # Original name: '  sARaH dAVis  '


# -----------------------------------------------------------------------------
# Step 9
# -----------------------------------------------------------------------------
# The .title() method capitalizes the first letter of each word. Here is an
# example:
#
#     lowercase = 'hello world'
#     title_case = lowercase.title()
#     print(title_case)  # Hello World
#
# Task: Create a variable named clean_name and assign it the result of
# calling .title() on messy_name.

# email = 'alice.johnson@company.com'
# print(f'Email: {email}')                 # Email: alice.johnson@company.com
#
# at_position = email.find('@')
# print(f'Position of @: {at_position}')   # Position of @: 13
#
# username = email[:at_position]
# print(f'Username: {username}')           # Username: alice.johnson
#
# has_at = '@' in email
# print(f'Has @ symbol: {has_at}')         # Has @ symbol: True
#
# has_com = '.com' in email
# print(f'Has .com: {has_com}')            # Has .com: True
#
# messy_name = '  sARaH dAVis  '
# print(f"Original name: '{messy_name}'")  # Original name: '  sARaH dAVis  '
#
# clean_name = messy_name.title()


# -----------------------------------------------------------------------------
# Step 10
# -----------------------------------------------------------------------------
# The .strip() method removes whitespace from both ends of a string:
#
#     messy = '  hello world  '
#     clean = messy.strip()
#     print(clean)  # hello world
#
# You can chain .strip() and .title() to remove whitespace from both ends of
# a string and capitalize the first letter of each word. Each method operates
# on the result of the previous call. Here, .title() operates on the string
# returned by .strip():
#
#     messy = '  hello world  '
#     clean = messy.strip().title()
#     print(clean)  # Hello World
#
# Task: Update the value of clean_name to call .strip() on messy_name before
# .title(). After that, print clean_name so that the output reads:
#
#     Cleaned name: 'Sarah Davis'

# email = 'alice.johnson@company.com'
# print(f'Email: {email}')                 # Email: alice.johnson@company.com
#
# at_position = email.find('@')
# print(f'Position of @: {at_position}')   # Position of @: 13
#
# username = email[:at_position]
# print(f'Username: {username}')           # Username: alice.johnson
#
# has_at = '@' in email
# print(f'Has @ symbol: {has_at}')         # Has @ symbol: True
#
# has_com = '.com' in email
# print(f'Has .com: {has_com}')            # Has .com: True
#
# messy_name = '  sARaH dAVis  '
# print(f"Original name: '{messy_name}'")  # Original name: '  sARaH dAVis  '
#
# clean_name = messy_name.strip().title()
# print(f"Cleaned name: '{clean_name}'")   # Cleaned name: 'Sarah Davis'


# -----------------------------------------------------------------------------
# Step 11
# -----------------------------------------------------------------------------
# The .lower() method converts all characters in a string to lowercase. This
# is useful for normalizing email addresses:
#
#     upper_greet = 'HELLO WORLD'
#     lower_greet = upper_greet.lower()
#     print(lower_greet)  # hello world
#
# You can chain .strip() and .lower() on a string the same way:
#
#     messy = '  HELLO WORLD  '
#     clean = messy.strip().lower()
#     print(clean)  # hello world
#
# Task: Create a variable named messy_email and assign it the string
# SARAH.DAVIS@COMPANY.COM with two leading spaces and two trailing spaces.
#
# Then call .strip().lower() on messy_email, assign the result to a variable
# named clean_email, and print both so that the output reads:
#
#     Original email: '  SARAH.DAVIS@COMPANY.COM  '
#     Cleaned email: 'sarah.davis@company.com'

# email = 'alice.johnson@company.com'
# print(f'Email: {email}')                 # Email: alice.johnson@company.com
#
# at_position = email.find('@')
# print(f'Position of @: {at_position}')   # Position of @: 13
#
# username = email[:at_position]
# print(f'Username: {username}')           # Username: alice.johnson
#
# has_at = '@' in email
# print(f'Has @ symbol: {has_at}')         # Has @ symbol: True
#
# has_com = '.com' in email
# print(f'Has .com: {has_com}')            # Has .com: True
#
# messy_name = '  sARaH dAVis  '
# print(f"Original name: '{messy_name}'")  # Original name: '  sARaH dAVis  '
#
# clean_name = messy_name.strip().title()
# print(f"Cleaned name: '{clean_name}'")   # Cleaned name: 'Sarah Davis'
#
# messy_email = '  SARAH.DAVIS@COMPANY.COM  '
# clean_email = messy_email.strip().lower()
# print(f"Original email: '{messy_email}'")  # Original email: '  SARAH.DAVIS@COMPANY.COM  '
# print(f"Cleaned email: '{clean_email}'")   # Cleaned email: 'sarah.davis@company.com'


# -----------------------------------------------------------------------------
# Step 12
# -----------------------------------------------------------------------------
# The .upper() method converts all characters in a string to uppercase. This
# is useful for things like name badges or headings:
#
#     name = 'sarah davis'
#     badge = name.upper()
#     print(badge)  # SARAH DAVIS
#
# Task: Create a variable named name_badge and assign it the result of
# calling .upper() on clean_name. Then print name_badge so that the output
# reads: Name badge: SARAH DAVIS

email = 'alice.johnson@company.com'
print(f'Email: {email}')                   # Email: alice.johnson@company.com

at_position = email.find('@')
print(f'Position of @: {at_position}')     # Position of @: 13

username = email[:at_position]
print(f'Username: {username}')             # Username: alice.johnson

has_at = '@' in email
print(f'Has @ symbol: {has_at}')           # Has @ symbol: True

has_com = '.com' in email
print(f'Has .com: {has_com}')              # Has .com: True

messy_name = '  sARaH dAVis  '
print(f"Original name: '{messy_name}'")    # Original name: '  sARaH dAVis  '

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")     # Cleaned name: 'Sarah Davis'

messy_email = '  SARAH.DAVIS@COMPANY.COM  '
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")  # Original email: '  SARAH.DAVIS@COMPANY.COM  '
print(f"Cleaned email: '{clean_email}'")   # Cleaned email: 'sarah.davis@company.com'

name_badge = clean_name.upper()
print(f'Name badge: {name_badge}')         # Name badge: SARAH DAVIS
