# =============================================================================
#  Workshop 3: Working with Methods
# =============================================================================


# -----------------------------------------------------------------------------
#  Step 1
# -----------------------------------------------------------------------------
# In this workshop, you will practice working with methods.
#
# Task: Start by creating a variable named email and assigning it the string
# 'alice.johnson@company.com'.

# email = 'alice.johnson@company.com'


# -----------------------------------------------------------------------------
#  Step 2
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
#  Step 3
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
#  Step 4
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
#  Step 5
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
#  Step 6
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
#  Step 7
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
#  Step 8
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
#  Step 9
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
#  Step 10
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
#  Step 11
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
#  Step 12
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
#
# name_badge = clean_name.upper()
# print(f'Name badge: {name_badge}')       # Name badge: SARAH DAVIS


# -----------------------------------------------------------------------------
#  Step 13
# -----------------------------------------------------------------------------
# You already used .find() and slicing on the email variable. Now you will
# use the same technique on clean_email.
#
# Task: Find the position of the @ character in clean_email and store it in a
# variable named at_pos. Then use slicing to extract everything before the @
# and store it in a variable named email_user. Finally, print clean_email and
# email_user so that the output reads:
#
#     Email: sarah.davis@company.com
#     Username: sarah.davis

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
#
# name_badge = clean_name.upper()
# print(f'Name badge: {name_badge}')       # Name badge: SARAH DAVIS
#
# at_pos = clean_email.find('@')
# email_user = clean_email[:at_pos]
# print(f'Email: {clean_email}')           # Email: sarah.davis@company.com
# print(f'Username: {email_user}')         # Username: sarah.davis


# -----------------------------------------------------------------------------
#  Step 14
# -----------------------------------------------------------------------------
# The .replace(old, new) method replaces every occurrence of the substring
# old with the substring new. You can also chain it with other methods. Here
# is an example:
#
#     text = 'john.doe'
#     name = text.replace('.', ' ').title()
#     print(name)  # John Doe
#
# Task: Replace . with a single space in email_user, then call .title() on the
# result. Assign the result to a variable named display_name. Then print
# display_name so that the output reads: Display name: Sarah Davis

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
#
# name_badge = clean_name.upper()
# print(f'Name badge: {name_badge}')       # Name badge: SARAH DAVIS
#
# at_pos = clean_email.find('@')
# email_user = clean_email[:at_pos]
# print(f'Email: {clean_email}')           # Email: sarah.davis@company.com
# print(f'Username: {email_user}')         # Username: sarah.davis
#
# display_name = email_user.replace('.', ' ').title()
# print(f'Display name: {display_name}')   # Display name: Sarah Davis


# -----------------------------------------------------------------------------
#  Step 15
# -----------------------------------------------------------------------------
# You can also use .replace() to remove unwanted characters, for example
# removing dashes from a phone number:
#
#     phone = '456-147'
#     clean = phone.replace('-', '')
#     print(clean)  # 456147
#
# Task: Create a variable named phone and assign it the string 123-456-7890.
# Then replace - with an empty string and assign the result to a variable
# named phone_clean. Print both so that the output reads:
#
#     Phone with dashes: 123-456-7890
#     Phone without dashes: 1234567890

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
#
# name_badge = clean_name.upper()
# print(f'Name badge: {name_badge}')       # Name badge: SARAH DAVIS
#
# at_pos = clean_email.find('@')
# email_user = clean_email[:at_pos]
# print(f'Email: {clean_email}')           # Email: sarah.davis@company.com
# print(f'Username: {email_user}')         # Username: sarah.davis
#
# display_name = email_user.replace('.', ' ').title()
# print(f'Display name: {display_name}')   # Display name: Sarah Davis
#
# phone = '123-456-7890'
# phone_clean = phone.replace('-', '')
# print(f'Phone with dashes: {phone}')     # Phone with dashes: 123-456-7890
# print(f'Phone without dashes: {phone_clean}')  # Phone without dashes: 1234567890


# -----------------------------------------------------------------------------
#  Step 16
# -----------------------------------------------------------------------------
# The .split(separator) method splits a string into a list of substrings at
# each occurrence of separator. Here is an example:
#
#     fruits = 'apple, banana, cherry'
#     parts = fruits.split(', ')
#     print(parts)  # ['apple', 'banana', 'cherry']
#
# Task: Create a variable named full_address and assign it the string
# 123 Main Street, Springfield, IL. Then create address_parts by splitting
# full_address on a comma followed by a single space. Print address_parts so
# that the output reads:
#
#     Address parts: ['123 Main Street', 'Springfield', 'IL']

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
#
# name_badge = clean_name.upper()
# print(f'Name badge: {name_badge}')       # Name badge: SARAH DAVIS
#
# at_pos = clean_email.find('@')
# email_user = clean_email[:at_pos]
# print(f'Email: {clean_email}')           # Email: sarah.davis@company.com
# print(f'Username: {email_user}')         # Username: sarah.davis
#
# display_name = email_user.replace('.', ' ').title()
# print(f'Display name: {display_name}')   # Display name: Sarah Davis
#
# phone = '123-456-7890'
# phone_clean = phone.replace('-', '')
# print(f'Phone with dashes: {phone}')     # Phone with dashes: 123-456-7890
# print(f'Phone without dashes: {phone_clean}')  # Phone without dashes: 1234567890
#
# full_address = '123 Main Street, Springfield, IL'
# address_parts = full_address.split(', ')
# print(f'Address parts: {address_parts}')  # Address parts: ['123 Main Street', 'Springfield', 'IL']


# -----------------------------------------------------------------------------
#  Step 17
# -----------------------------------------------------------------------------
# The .join(list) method is the opposite of .split(). It joins a list of
# strings into one string, using the string it is called on as the separator.
# Here is an example:
#
#     parts = ['apple', 'banana', 'cherry']
#     joined = ' - '.join(parts)
#     print(joined)  # apple - banana - cherry
#
# Task: Join the elements of address_parts with a | character surrounded by
# spaces, and assign the result to a variable named rejoined. Then print
# rejoined so that the output reads:
#
#     Rejoined: 123 Main Street | Springfield | IL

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
#
# name_badge = clean_name.upper()
# print(f'Name badge: {name_badge}')       # Name badge: SARAH DAVIS
#
# at_pos = clean_email.find('@')
# email_user = clean_email[:at_pos]
# print(f'Email: {clean_email}')           # Email: sarah.davis@company.com
# print(f'Username: {email_user}')         # Username: sarah.davis
#
# display_name = email_user.replace('.', ' ').title()
# print(f'Display name: {display_name}')   # Display name: Sarah Davis
#
# phone = '123-456-7890'
# phone_clean = phone.replace('-', '')
# print(f'Phone with dashes: {phone}')     # Phone with dashes: 123-456-7890
# print(f'Phone without dashes: {phone_clean}')  # Phone without dashes: 1234567890
#
# full_address = '123 Main Street, Springfield, IL'
# address_parts = full_address.split(', ')
# print(f'Address parts: {address_parts}')  # Address parts: ['123 Main Street', 'Springfield', 'IL']
#
# rejoined = ' | '.join(address_parts)
# print(f'Rejoined: {rejoined}')           # Rejoined: 123 Main Street | Springfield | IL


# -----------------------------------------------------------------------------
#  Step 18
# -----------------------------------------------------------------------------
# Sometimes you need to check how a string starts. Python provides the
# .startswith() method for this. It returns True if the string begins with
# the given prefix; otherwise it returns False. Here is an example:
#
#     code = 'EMP-001'
#     print(code.startswith('EMP'))  # True
#     print(code.startswith('001'))  # False
#
# Task: Create a variable named employee_code and assign it the string
# EMP-2024-SD. Then create a variable named starts_with_emp that checks
# whether employee_code starts with EMP.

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
#
# name_badge = clean_name.upper()
# print(f'Name badge: {name_badge}')       # Name badge: SARAH DAVIS
#
# at_pos = clean_email.find('@')
# email_user = clean_email[:at_pos]
# print(f'Email: {clean_email}')           # Email: sarah.davis@company.com
# print(f'Username: {email_user}')         # Username: sarah.davis
#
# display_name = email_user.replace('.', ' ').title()
# print(f'Display name: {display_name}')   # Display name: Sarah Davis
#
# phone = '123-456-7890'
# phone_clean = phone.replace('-', '')
# print(f'Phone with dashes: {phone}')     # Phone with dashes: 123-456-7890
# print(f'Phone without dashes: {phone_clean}')  # Phone without dashes: 1234567890
#
# full_address = '123 Main Street, Springfield, IL'
# address_parts = full_address.split(', ')
# print(f'Address parts: {address_parts}')  # Address parts: ['123 Main Street', 'Springfield', 'IL']
#
# rejoined = ' | '.join(address_parts)
# print(f'Rejoined: {rejoined}')           # Rejoined: 123 Main Street | Springfield | IL
#
# employee_code = 'EMP-2024-SD'
# starts_with_emp = employee_code.startswith('EMP')


# -----------------------------------------------------------------------------
#  Step 19
# -----------------------------------------------------------------------------
# You might also need to check how a string ends. Python provides the
# .endswith() method for this. It returns True if the string ends with the
# given suffix, and False if it does not. Here is an example:
#
#     code = 'EMP-001'
#     print(code.endswith('EMP'))  # False
#     print(code.endswith('001'))  # True
#
# Task: Create a variable named ends_with_com that checks whether clean_email
# ends with .com.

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
#
# name_badge = clean_name.upper()
# print(f'Name badge: {name_badge}')       # Name badge: SARAH DAVIS
#
# at_pos = clean_email.find('@')
# email_user = clean_email[:at_pos]
# print(f'Email: {clean_email}')           # Email: sarah.davis@company.com
# print(f'Username: {email_user}')         # Username: sarah.davis
#
# display_name = email_user.replace('.', ' ').title()
# print(f'Display name: {display_name}')   # Display name: Sarah Davis
#
# phone = '123-456-7890'
# phone_clean = phone.replace('-', '')
# print(f'Phone with dashes: {phone}')     # Phone with dashes: 123-456-7890
# print(f'Phone without dashes: {phone_clean}')  # Phone without dashes: 1234567890
#
# full_address = '123 Main Street, Springfield, IL'
# address_parts = full_address.split(', ')
# print(f'Address parts: {address_parts}')  # Address parts: ['123 Main Street', 'Springfield', 'IL']
#
# rejoined = ' | '.join(address_parts)
# print(f'Rejoined: {rejoined}')           # Rejoined: 123 Main Street | Springfield | IL
#
# employee_code = 'EMP-2024-SD'
# starts_with_emp = employee_code.startswith('EMP')
# ends_with_com = clean_email.endswith('.com')


# -----------------------------------------------------------------------------
#  Step 20
# -----------------------------------------------------------------------------
# Task: Print employee_code, starts_with_emp, clean_email, and ends_with_com
# so that the output reads:
#
#     Code: EMP-2024-SD
#     Starts with EMP: True
#     Clean email: sarah.davis@company.com
#     Ends with .com: True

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
#
# name_badge = clean_name.upper()
# print(f'Name badge: {name_badge}')       # Name badge: SARAH DAVIS
#
# at_pos = clean_email.find('@')
# email_user = clean_email[:at_pos]
# print(f'Email: {clean_email}')           # Email: sarah.davis@company.com
# print(f'Username: {email_user}')         # Username: sarah.davis
#
# display_name = email_user.replace('.', ' ').title()
# print(f'Display name: {display_name}')   # Display name: Sarah Davis
#
# phone = '123-456-7890'
# phone_clean = phone.replace('-', '')
# print(f'Phone with dashes: {phone}')     # Phone with dashes: 123-456-7890
# print(f'Phone without dashes: {phone_clean}')  # Phone without dashes: 1234567890
#
# full_address = '123 Main Street, Springfield, IL'
# address_parts = full_address.split(', ')
# print(f'Address parts: {address_parts}')  # Address parts: ['123 Main Street', 'Springfield', 'IL']
#
# rejoined = ' | '.join(address_parts)
# print(f'Rejoined: {rejoined}')           # Rejoined: 123 Main Street | Springfield | IL
#
# employee_code = 'EMP-2024-SD'
# starts_with_emp = employee_code.startswith('EMP')
# ends_with_com = clean_email.endswith('.com')
#
# print(f'Code: {employee_code}')          # Code: EMP-2024-SD
# print(f'Starts with EMP: {starts_with_emp}')  # Starts with EMP: True
# print(f'Clean email: {clean_email}')     # Clean email: sarah.davis@company.com
# print(f'Ends with .com: {ends_with_com}')  # Ends with .com: True


# -----------------------------------------------------------------------------
#  Step 21
# -----------------------------------------------------------------------------
# The .count(substring) method returns the number of non-overlapping
# occurrences of a substring in a string. Here is an example:
#
#     text = 'banana'
#     print(text.count('a'))  # 3
#
# Task: Create two variables named dot_count and dash_count. dot_count should
# count how many . characters appear in clean_email, and dash_count should
# count how many - characters appear in employee_code.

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
#
# name_badge = clean_name.upper()
# print(f'Name badge: {name_badge}')       # Name badge: SARAH DAVIS
#
# at_pos = clean_email.find('@')
# email_user = clean_email[:at_pos]
# print(f'Email: {clean_email}')           # Email: sarah.davis@company.com
# print(f'Username: {email_user}')         # Username: sarah.davis
#
# display_name = email_user.replace('.', ' ').title()
# print(f'Display name: {display_name}')   # Display name: Sarah Davis
#
# phone = '123-456-7890'
# phone_clean = phone.replace('-', '')
# print(f'Phone with dashes: {phone}')     # Phone with dashes: 123-456-7890
# print(f'Phone without dashes: {phone_clean}')  # Phone without dashes: 1234567890
#
# full_address = '123 Main Street, Springfield, IL'
# address_parts = full_address.split(', ')
# print(f'Address parts: {address_parts}')  # Address parts: ['123 Main Street', 'Springfield', 'IL']
#
# rejoined = ' | '.join(address_parts)
# print(f'Rejoined: {rejoined}')           # Rejoined: 123 Main Street | Springfield | IL
#
# employee_code = 'EMP-2024-SD'
# starts_with_emp = employee_code.startswith('EMP')
# ends_with_com = clean_email.endswith('.com')
#
# print(f'Code: {employee_code}')          # Code: EMP-2024-SD
# print(f'Starts with EMP: {starts_with_emp}')  # Starts with EMP: True
# print(f'Clean email: {clean_email}')     # Clean email: sarah.davis@company.com
# print(f'Ends with .com: {ends_with_com}')  # Ends with .com: True
#
# dot_count = clean_email.count('.')
# dash_count = employee_code.count('-')


# -----------------------------------------------------------------------------
#  Step 22
# -----------------------------------------------------------------------------
# Task: Print dot_count and dash_count so that the output reads:
#
#     Dots in email: 2
#     Dashes in code: 2
#
# With that, your employee profile validator is complete!
#
# The final solution below is left uncommented so you can run this file.

email = 'alice.johnson@company.com'
print(f'Email: {email}')                 # Email: alice.johnson@company.com

at_position = email.find('@')
print(f'Position of @: {at_position}')   # Position of @: 13

username = email[:at_position]
print(f'Username: {username}')           # Username: alice.johnson

has_at = '@' in email
print(f'Has @ symbol: {has_at}')         # Has @ symbol: True

has_com = '.com' in email
print(f'Has .com: {has_com}')            # Has .com: True

messy_name = '  sARaH dAVis  '
print(f"Original name: '{messy_name}'")  # Original name: '  sARaH dAVis  '

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")   # Cleaned name: 'Sarah Davis'

messy_email = '  SARAH.DAVIS@COMPANY.COM  '
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")  # Original email: '  SARAH.DAVIS@COMPANY.COM  '
print(f"Cleaned email: '{clean_email}'")   # Cleaned email: 'sarah.davis@company.com'

name_badge = clean_name.upper()
print(f'Name badge: {name_badge}')       # Name badge: SARAH DAVIS

at_pos = clean_email.find('@')
email_user = clean_email[:at_pos]
print(f'Email: {clean_email}')           # Email: sarah.davis@company.com
print(f'Username: {email_user}')         # Username: sarah.davis

display_name = email_user.replace('.', ' ').title()
print(f'Display name: {display_name}')   # Display name: Sarah Davis

phone = '123-456-7890'
phone_clean = phone.replace('-', '')
print(f'Phone with dashes: {phone}')     # Phone with dashes: 123-456-7890
print(f'Phone without dashes: {phone_clean}')  # Phone without dashes: 1234567890

full_address = '123 Main Street, Springfield, IL'
address_parts = full_address.split(', ')
print(f'Address parts: {address_parts}')  # Address parts: ['123 Main Street', 'Springfield', 'IL']

rejoined = ' | '.join(address_parts)
print(f'Rejoined: {rejoined}')           # Rejoined: 123 Main Street | Springfield | IL

employee_code = 'EMP-2024-SD'
starts_with_emp = employee_code.startswith('EMP')
ends_with_com = clean_email.endswith('.com')

print(f'Code: {employee_code}')          # Code: EMP-2024-SD
print(f'Starts with EMP: {starts_with_emp}')  # Starts with EMP: True
print(f'Clean email: {clean_email}')     # Clean email: sarah.davis@company.com
print(f'Ends with .com: {ends_with_com}')  # Ends with .com: True

dot_count = clean_email.count('.')
dash_count = employee_code.count('-')

print(f'Dots in email: {dot_count}')     # Dots in email: 2
print(f'Dashes in code: {dash_count}')   # Dashes in code: 2
