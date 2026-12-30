# =============================================================================
#  What Are Some Common String Methods in Python?
# =============================================================================
#
# A method is a function that you call on a value. To call a string method,
# write the string (or its variable name), followed by a dot and the method
# call. You will learn more about methods when you study classes and objects.
#
# Here are some common string methods:


# -----------------------------------------------------------------------------
#  upper()
# -----------------------------------------------------------------------------
# Returns a new string with all characters converted to uppercase.

# my_str = 'Hello World'
# uppercase_my_str = my_str.upper()
# print(uppercase_my_str)  # HELLO WORLD


# -----------------------------------------------------------------------------
#  lower()
# -----------------------------------------------------------------------------
# Returns a new string with all characters converted to lowercase.

# my_str = 'Hello World'
# lowercase_my_str = my_str.lower()
# print(lowercase_my_str)  # hello world


# -----------------------------------------------------------------------------
#  strip()
# -----------------------------------------------------------------------------
# Returns a new string with the specified leading and trailing characters
# removed. If no argument is passed, it removes leading and trailing
# whitespace.

# my_str = '   Hello World   '
# trimmed_my_str = my_str.strip()
# print(trimmed_my_str)  # Hello World


# -----------------------------------------------------------------------------
#  replace(old, new)
# -----------------------------------------------------------------------------
# Returns a new string with all occurrences of `old` replaced by `new`.

# my_str = 'Hello World'
# replaced_my_str = my_str.replace('Hello', 'Hi')
# print(replaced_my_str)  # Hi World


# -----------------------------------------------------------------------------
#  split(separator)
# -----------------------------------------------------------------------------
# Splits a string on the specified separator into a list of strings.
# (A list groups values between square brackets.) If no separator is
# specified, split() splits on whitespace by default.

# my_str = 'Hello World'
# split_words = my_str.split()
# print(split_words)  # ['Hello', 'World']


# -----------------------------------------------------------------------------
#  join(iterable)
# -----------------------------------------------------------------------------
# Joins the strings in a collection into a single string, using the string
# it is called on as the separator.

# my_list = ['Hello', 'World']
# joined_my_list = ' '.join(my_list)
# print(joined_my_list)  # Hello World


# -----------------------------------------------------------------------------
#  startswith(prefix)
# -----------------------------------------------------------------------------
# Returns a boolean indicating whether a string starts with the specified
# prefix.

# my_str = 'Hello World'
# starts_with_hello = my_str.startswith('Hello')
# print(starts_with_hello)  # True


# -----------------------------------------------------------------------------
#  endswith(suffix)
# -----------------------------------------------------------------------------
# Returns a boolean indicating whether a string ends with the specified
# suffix.

# my_str = 'Hello World'
# ends_with_world = my_str.endswith('World')
# print(ends_with_world)  # True


# -----------------------------------------------------------------------------
#  find(substring)
# -----------------------------------------------------------------------------
# Returns the index of the first occurrence of `substring`, or -1 if it
# doesn't find one.

# my_str = 'Hello World'
# world_index = my_str.find('World')
# print(world_index)  # 6


# -----------------------------------------------------------------------------
#  count(substring)
# -----------------------------------------------------------------------------
# Returns the number of non-overlapping occurrences of a substring in a
# string.

# my_str = 'Hello World'
# o_count = my_str.count('o')
# print(o_count)  # 2


# -----------------------------------------------------------------------------
#  capitalize()
# -----------------------------------------------------------------------------
# Returns a new string with the first character uppercase and the rest
# lowercase.

# my_str = 'hello World'
# capitalized_my_str = my_str.capitalize()
# print(capitalized_my_str)  # Hello world


# -----------------------------------------------------------------------------
#  isupper()
# -----------------------------------------------------------------------------
# Returns True if the string contains at least one cased character and all
# cased characters are uppercase. Otherwise, it returns False.

# my_str = 'Hello World'
# is_all_uppercase = my_str.isupper()
# print(is_all_uppercase)  # False


# -----------------------------------------------------------------------------
#  islower()
# -----------------------------------------------------------------------------
# Returns True if the string contains at least one cased character and all
# cased characters are lowercase. Otherwise, it returns False.

# my_str = 'hello world'
# is_all_lowercase = my_str.islower()
# print(is_all_lowercase)  # True


# -----------------------------------------------------------------------------
#  title()
# -----------------------------------------------------------------------------
# Returns a new string with the first letter of each word capitalized and
# the remaining letters lowercase.

# my_str = 'hello world'
# title_case_my_str = my_str.title()
# print(title_case_my_str)  # Hello World


# =============================================================================
#  Review Questions
# =============================================================================

# Q1: Which methods check whether all letters in a string are uppercase, and
#     whether all letters are lowercase?
# A:  isupper() and islower().

# Q2: How can you replace all occurrences of part of a string with another
#     string?
# A:  Use the replace() method, passing the old text and the new text.

# Q3: What does the upper() method do?
# A:  It returns a new string with all characters converted to uppercase.


# =============================================================================
#  Mini Program: Messy Text Cleaner
# =============================================================================
# This program takes a messy sentence and cleans it up, using every method
# from this lesson. It also proves that methods return a NEW string and leave
# the original alone.
#
# The code below is left uncommented so you can run this file.

messy = '   pYTHON is HARD to learn   '

# Clean the text: strip() cuts the outer spaces, replace() swaps a word.
clean = messy.strip()
clean = clean.replace('HARD', 'fun')
print(clean)  # pYTHON is fun to learn

# Change the capital letters in four different ways.
shout = clean.upper()
sentence = clean.capitalize()
print(shout)          # PYTHON IS FUN TO LEARN
print(clean.lower())  # python is fun to learn
print(sentence)       # Python is fun to learn
print(clean.title())  # Python Is Fun To Learn

# split() cuts the sentence into a list of words. join() glues them back
# together, using '-' as the glue.
words = sentence.split()
print(words)            # ['Python', 'is', 'fun', 'to', 'learn']
print('-'.join(words))  # Python-is-fun-to-learn

# Ask questions about the text. These methods answer True or False.
print('Starts with Python?', sentence.startswith('Python'))
# Starts with Python? True
print('Ends with learn?', sentence.endswith('learn'))
# Ends with learn? True
print('Is shout uppercase?', shout.isupper())  # Is shout uppercase? True
print('Is shout lowercase?', shout.islower())  # Is shout lowercase? False

# Search the text: find() gives a position, count() gives a total.
print('Position of fun:', sentence.find('fun'))  # Position of fun: 10
print('How many n:', sentence.count('n'))        # How many n: 3

# The original never changed. The [ ] make its outer spaces visible.
print('Original: [' + messy + ']')
# Original: [   pYTHON is HARD to learn   ]
