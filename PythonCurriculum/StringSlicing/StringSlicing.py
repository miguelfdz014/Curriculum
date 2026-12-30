# =============================================================================
#  What Is String Slicing, and How Does It Work?
# =============================================================================
#
# In a previous lesson, you learned how each character in a string can be
# identified by its index (starting from zero) and accessed using bracket
# notation:

# my_str = "Hello world"
#
# print(my_str[0])   # H
# print(my_str[6])   # w
# print(my_str[-1])  # d


# -----------------------------------------------------------------------------
#  string[start:stop]
# -----------------------------------------------------------------------------
# If you want to extract the characters from one index to another, separate
# the start and stop indices with a colon:

# my_str = 'Hello world'
# print(my_str[1:4])  # ell

# Note that the stop index is non-inclusive, so [1:4] extracts the characters
# from index 1 up to, but not including, the character at index 4.


# -----------------------------------------------------------------------------
#  Omitting start or stop
# -----------------------------------------------------------------------------
# You can also omit the start and stop indices, and Python will default to 0
# or the end of the string, respectively. For example, here's what happens if
# you omit the start index:

# my_str = 'Hello world'
# print(my_str[:7])  # Hello w

# This extracts everything from index 0 up to (but not including) the
# character at index 7. And here's what happens if you omit the stop index:

# my_str = 'Hello world'
# print(my_str[8:])  # rld

# This extracts everything from the character at index 8 until the end of the
# string.
#
# Note that slicing a string does not modify the original string:

# my_str = "Hello world"
# print(my_str[8:])  # rld
# print(my_str)      # Hello world

# You can also omit both the start and stop indices, which extracts the whole
# string:

# my_str = 'Hello world'
# print(my_str[:])  # Hello world


# -----------------------------------------------------------------------------
#  string[start:stop:step]
# -----------------------------------------------------------------------------
# Apart from the start and stop indices, there's also an optional step
# parameter, which is used to specify the increment between each index in
# the slice.
#
# Here's the syntax for that:
#     string[start:stop:step]

# my_str = 'Hello world'
# print(my_str[0:11:2])  # Hlowrd

# How [0:11:2] works: start at index 0, stop before index 11, and jump 2
# indices each time.
#
#     H   e   l   l   o       w   o   r   l   d
#     0   1   2   3   4   5   6   7   8   9   10
#
# Indices taken: 0, 2, 4, 6, 8, 10  ->  H, l, o, w, r, d  ->  Hlowrd
#
# - The space at index 5 counts as a character too; it just gets skipped.
# - The next jump would be index 12, which is past the stop (11), so the
#   slice ends.
#
# Comparing steps:
#     step 1 (default) takes every character:  my_str[0:11]   -> Hello world
#     step 3 takes one, skips two:             my_str[0:11:3] -> Hlwl
#                                              (indices 0, 3, 6, 9)
#
# Since the string has exactly 11 characters, my_str[::2] gives the same
# result -> Hlowrd


# -----------------------------------------------------------------------------
#  Reversing a String
# -----------------------------------------------------------------------------
# A helpful trick you can do with the step parameter is to reverse a string
# by setting step to -1 and leaving start and stop blank:

# my_str = 'Hello World'
# print(my_str[::-1])  # dlroW olleH

# How [::-1] works: a blank start and stop mean "the whole string," and a
# step of -1 walks backward one character at a time, from the last character
# (d) to the first (H).


# =============================================================================
#  Review Questions
# =============================================================================

# Q1: How do you extract a specific portion of a string in Python?
# A:  Use square brackets with start and stop positions.

# Q2: What is the outcome of 'Hello'[2:]?
# A:  llo


# =============================================================================
#  Mini Program: Secret Word Slicer
# =============================================================================
# This program cuts one word into different pieces. It proves how start, stop
# and step work, and that slicing never changes the original string.
#
# The code below is left uncommented so you can run this file.

#     P   y   t   h   o   n
#     0   1   2   3   4   5
word = 'Python'

# One index gives you one character. Negative indices count from the end.
print('First letter:', word[0])  # First letter: P
print('Last letter:', word[-1])  # Last letter: n

# [start:stop] stops BEFORE the stop index, so index 4 is not included.
print('From 1 to 4:', word[1:4])  # From 1 to 4: yth

# A blank start means "from the beginning". A blank stop means "to the end".
print('First two:', word[:2])   # First two: Py
print('The rest:', word[2:])    # The rest: thon

# The third number is the step: 2 takes every second letter.
print('Every second:', word[::2])  # Every second: Pto

# A step of -1 walks backward, which reverses the word.
print('Reversed:', word[::-1])  # Reversed: nohtyP

# After all that slicing, the original word is still the same.
print('Original:', word)  # Original: Python
