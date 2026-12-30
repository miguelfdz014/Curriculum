# =============================================================================
#  Workshop 8: Photo Gallery in the Terminal
# =============================================================================


# -----------------------------------------------------------------------------
#  Step 1
# -----------------------------------------------------------------------------
# In this workshop, you will write Python code to display a photo gallery in
# the terminal.
#
# Task: On line 1 of the code editor, add the text 'Welcome to my Python Photo
# Gallery'. Be sure to include the quotes, and make sure there are no spaces
# before the text. Then click the "Check Your Code" button.
#
# Note: This step is only for the course's own code editor, so it can be
# ignored here.

# 'Welcome to my Python Photo Gallery'


# -----------------------------------------------------------------------------
#  Step 2
# -----------------------------------------------------------------------------
# The text you created is a string: a sequence of characters surrounded by
# single or double quotes. You can use print() to display a string in the
# terminal, like this:
#
#     print('Welcome to my Python Photo Gallery')
#
# Task: Add print() around your existing string to match the example. Your
# message should now display in the terminal.
#
# Important: In Python, unexpected spaces at the beginning of a line can cause
# an error. For this workshop, make sure there are no spaces at the start of
# any line you write.

# print('Welcome to my Python Photo Gallery')
# Output: Welcome to my Python Photo Gallery


# -----------------------------------------------------------------------------
#  Step 3
# -----------------------------------------------------------------------------
# The quotes surrounding a string mark where it starts and ends. They are not
# part of the string's value, which is why they are not displayed in the
# terminal.
#
# The first picture in your photo gallery will show two people.
#
# Task: Below your existing code, create a new string that looks like this:
# '(^_^)'. This string will be the face for each person.

# print('Welcome to my Python Photo Gallery')
# '(^_^)'


# -----------------------------------------------------------------------------
#  Step 4
# -----------------------------------------------------------------------------
# Variables allow you to store values, such as strings, so you can use them
# later. To create one, write the variable name, followed by the assignment
# operator (=) and the value you want to store:
#
#     person_face = '(^_^)'
#
# Task: Create a variable named person_face and assign it the string you just
# created.

# print('Welcome to my Python Photo Gallery')
# person_face = '(^_^)'


# -----------------------------------------------------------------------------
#  Step 5
# -----------------------------------------------------------------------------
# You previously used print() to display a string. You can also use it to
# display a variable:
#
#     print(person_face)
#
# Task: Add the print() call at the bottom of your code, with your person_face
# variable between the parentheses, to display it in the terminal.

# print('Welcome to my Python Photo Gallery')
# person_face = '(^_^)'
# print(person_face)  # (^_^)


# -----------------------------------------------------------------------------
#  Step 6
# -----------------------------------------------------------------------------
# You should now see a face in the terminal. Your person_face variable holds a
# string value, so printing it displayed that string.
#
# Good variable names describe the value they hold, like person_face. You
# should avoid names that make your code harder to understand.
#
# Task: Using the previous variable you created as a guide, create a new
# variable below it named person_arms and assign it the string '>-|-<'.

# print('Welcome to my Python Photo Gallery')
# person_face = '(^_^)'
# print(person_face)
# person_arms = '>-|-<'


# -----------------------------------------------------------------------------
#  Step 7
# -----------------------------------------------------------------------------
# A function is a reusable piece of code that performs a task. The print()
# function comes with Python and is used to display text in the terminal. When
# you use a function, it's known as a function call.
#
# Task: Below your existing print() call, add another print() call to display
# the person_arms variable in the terminal.

# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
#
# print(person_face)
# print(person_arms)  # >-|-<


# -----------------------------------------------------------------------------
#  Step 8
# -----------------------------------------------------------------------------
# Your variable names are all lowercase words separated by underscores (_).
# This is the common convention in Python and is known as snake case.
#
# In Python, you can only use a variable after you've created it.
#
# Task: Create a new variable named person_legs and assign it the string
# '_/ \_'. Then add another print() call below your other ones to display it.
# You should now see a complete person in the terminal.
#
# Note: Recent versions of Python show a SyntaxWarning for the single backslash
# in this string, but the code still runs. Step 24 shows how to write a
# backslash reliably, and the final solution uses that fix.

# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# print(person_face)
# print(person_arms)
# print(person_legs)  # _/ \_


# -----------------------------------------------------------------------------
#  Step 9
# -----------------------------------------------------------------------------
# To complete your first picture, you will display another person next to the
# first one. You can print multiple variables in a single print() call by
# separating them with a comma (,) like this:
#
#     print(variable_1, variable_2)
#
# Task: Find the line where you print the person_face variable and add a second
# person_face to the same function call, separated by a comma.

# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# print(person_face, person_face)  # (^_^) (^_^)
# print(person_arms)
# print(person_legs)


# -----------------------------------------------------------------------------
#  Step 10
# -----------------------------------------------------------------------------
# Now there are two faces displayed. When you pass multiple variables to
# print() like that, Python separates them in the terminal with a space.
#
# Task: Finish the second person by adding another person_arms variable to the
# print() call that displays the arms, and another person_legs to the call that
# displays the legs. Separate them with commas like in the last step. Then
# admire the two people you displayed in the terminal. You've completed your
# first picture!

# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# print(person_face, person_face)
# print(person_arms, person_arms)  # >-|-< >-|-<
# print(person_legs, person_legs)  # _/ \_ _/ \_


# -----------------------------------------------------------------------------
#  Step 11
# -----------------------------------------------------------------------------
# Comments in Python start with the hash symbol (#). They look like this:
#
#     # This is a comment
#
# Task: Add the hash symbol at the start of the line of code that displays your
# welcome message to turn it into a comment.

# # print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# print(person_face, person_face)
# print(person_arms, person_arms)
# print(person_legs, person_legs)


# -----------------------------------------------------------------------------
#  Step 12
# -----------------------------------------------------------------------------
# Python ignores commented lines when running your code, so the welcome message
# no longer shows up in the terminal.
#
# Task: Remove the hash symbol from the welcome message line to uncomment it.
# Be sure to remove the leading space as well, so you don't get an error.

# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# print(person_face, person_face)
# print(person_arms, person_arms)
# print(person_legs, person_legs)


# -----------------------------------------------------------------------------
#  Step 13
# -----------------------------------------------------------------------------
# Comments are used to leave notes and explanations in your code.
#
# Task: Add a comment at the top of your code with the text Python program to
# display a photo gallery in the terminal.

# # Python program to display a photo gallery in the terminal
# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# print(person_face, person_face)
# print(person_arms, person_arms)
# print(person_legs, person_legs)


# -----------------------------------------------------------------------------
#  Step 14
# -----------------------------------------------------------------------------
# Variable names in Python can only contain letters, numbers, and underscores
# (_), and cannot start with a number. Using other characters or starting with
# a number will cause an error.
#
# Next, you will add a frame to your photo.
#
# Task: Create a frame variable and assign it a string with two vertical bars:
# '||'.

# # Python program to display a photo gallery in the terminal
# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# frame = '||'
#
# print(person_face, person_face)
# print(person_arms, person_arms)
# print(person_legs, person_legs)


# -----------------------------------------------------------------------------
#  Step 15
# -----------------------------------------------------------------------------
# Task: Add your frame variable at the start and end of the print() call that
# displays the two faces. Separate the variables with commas like you did
# earlier.

# # Python program to display a photo gallery in the terminal
# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# frame = '||'
#
# print(frame, person_face, person_face, frame)  # || (^_^) (^_^) ||
# print(person_arms, person_arms)
# print(person_legs, person_legs)


# -----------------------------------------------------------------------------
#  Step 16
# -----------------------------------------------------------------------------
# Task: Next, add your frame variable to the start and end of the other two
# print() calls that display the people, like you did in the previous step. You
# will then have a frame on the left and right of your two people.

# # Python program to display a photo gallery in the terminal
# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# frame = '||'
#
# print(frame, person_face, person_face, frame)
# print(frame, person_arms, person_arms, frame)  # || >-|-< >-|-< ||
# print(frame, person_legs, person_legs, frame)  # || _/ \_ _/ \_ ||


# -----------------------------------------------------------------------------
#  Step 17
# -----------------------------------------------------------------------------
# Strings can be joined together with the plus (+) operator. This is known as
# concatenation. Here's an example:
#
#     frame + '============='
#
# Task: Add a new print() call at the top of your photo that concatenates your
# frame variable and 13 equals signs (=) like the example.

# # Python program to display a photo gallery in the terminal
# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# frame = '||'
#
# print(frame + '=============')  # ||=============
# print(frame, person_face, person_face, frame)
# print(frame, person_arms, person_arms, frame)
# print(frame, person_legs, person_legs, frame)


# -----------------------------------------------------------------------------
#  Step 18
# -----------------------------------------------------------------------------
# Notice that concatenating the two strings displays them without a space in
# the terminal, as if they were one string.
#
# Task: On the same line, concatenate another frame variable at the end to
# complete the top of the frame.

# # Python program to display a photo gallery in the terminal
# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# frame = '||'
#
# print(frame + '=============' + frame)  # ||=============||
# print(frame, person_face, person_face, frame)
# print(frame, person_arms, person_arms, frame)
# print(frame, person_legs, person_legs, frame)


# -----------------------------------------------------------------------------
#  Step 19
# -----------------------------------------------------------------------------
# Task: Finally, complete your frame by adding another print() call at the
# bottom that concatenates two frame variables with a string of 13 equals signs
# in the middle, so it matches the top of the frame.

# # Python program to display a photo gallery in the terminal
# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# frame = '||'
#
# print(frame + '=============' + frame)
# print(frame, person_face, person_face, frame)
# print(frame, person_arms, person_arms, frame)
# print(frame, person_legs, person_legs, frame)
# print(frame + '=============' + frame)  # ||=============||


# -----------------------------------------------------------------------------
#  Step 20
# -----------------------------------------------------------------------------
# Next, you will add a cat photo to your gallery. You want a string for the top
# half of your cat like this:
#
#     '('.')__/'
#
# But if you tried to assign the above string to a variable, Python would treat
# the second apostrophe as the end of the string, and the rest of the text
# would cause an error. To include a quote inside a string, add a backslash (\)
# in front of it. This is called escaping. The backslash and quote together
# form an escape sequence.
#
# Task: Create a cat_top variable and assign it the string '(\'.\')__/'.

# # Python program to display a photo gallery in the terminal
# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# frame = '||'
#
# cat_top = '(\'.\')__/'
#
# print(frame + '=============' + frame)
# print(frame, person_face, person_face, frame)
# print(frame, person_arms, person_arms, frame)
# print(frame, person_legs, person_legs, frame)
# print(frame + '=============' + frame)


# -----------------------------------------------------------------------------
#  Step 21
# -----------------------------------------------------------------------------
# Task: Print your cat_top variable below your first photo. Notice that the
# backslashes aren't displayed in the terminal. Only the apostrophes are.

# # Python program to display a photo gallery in the terminal
# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# frame = '||'
#
# cat_top = '(\'.\')__/'
#
# print(frame + '=============' + frame)
# print(frame, person_face, person_face, frame)
# print(frame, person_arms, person_arms, frame)
# print(frame, person_legs, person_legs, frame)
# print(frame + '=============' + frame)
#
# print(cat_top)  # ('.')__/


# -----------------------------------------------------------------------------
#  Step 22
# -----------------------------------------------------------------------------
# Task: Next, create a cat_bottom variable and assign it the string '//\\'.

# # Python program to display a photo gallery in the terminal
# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# frame = '||'
#
# cat_top = '(\'.\')__/'
# cat_bottom = '//\\'
#
# print(frame + '=============' + frame)
# print(frame, person_face, person_face, frame)
# print(frame, person_arms, person_arms, frame)
# print(frame, person_legs, person_legs, frame)
# print(frame + '=============' + frame)
#
# print(cat_top)


# -----------------------------------------------------------------------------
#  Step 23
# -----------------------------------------------------------------------------
# Task: Print your cat_bottom variable below where you print the top of the
# cat.

# # Python program to display a photo gallery in the terminal
# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# frame = '||'
#
# cat_top = '(\'.\')__/'
# cat_bottom = '//\\'
#
# print(frame + '=============' + frame)
# print(frame, person_face, person_face, frame)
# print(frame, person_arms, person_arms, frame)
# print(frame, person_legs, person_legs, frame)
# print(frame + '=============' + frame)
#
# print(cat_top)
# print(cat_bottom)  # //\


# -----------------------------------------------------------------------------
#  Step 24
# -----------------------------------------------------------------------------
# In the terminal, the cat's legs are misaligned and only one backslash is
# displayed. To display a backslash reliably, you need to escape it by adding
# another backslash in front of it.
#
# Task: Fix your cat_bottom variable by adding four spaces at the start of the
# string to align the legs, and escape the two backslashes by adding two more
# backslashes. It should look like this:
#
#     cat_bottom = '    //\\\\'

# # Python program to display a photo gallery in the terminal
# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# frame = '||'
#
# cat_top = '(\'.\')__/'
# cat_bottom = '    //\\\\'
#
# print(frame + '=============' + frame)
# print(frame, person_face, person_face, frame)
# print(frame, person_arms, person_arms, frame)
# print(frame, person_legs, person_legs, frame)
# print(frame + '=============' + frame)
#
# print(cat_top)
# print(cat_bottom)  #     //\\


# -----------------------------------------------------------------------------
#  Step 25
# -----------------------------------------------------------------------------
# The cat's legs are fixed. Next, you will add a frame to your cat photo.
#
# Task: Add your frame variable at the start and end of the two print() calls
# that display your cat. Separate them with commas.

# # Python program to display a photo gallery in the terminal
# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# frame = '||'
#
# cat_top = '(\'.\')__/'
# cat_bottom = '    //\\\\'
#
# print(frame + '=============' + frame)
# print(frame, person_face, person_face, frame)
# print(frame, person_arms, person_arms, frame)
# print(frame, person_legs, person_legs, frame)
# print(frame + '=============' + frame)
#
# print(frame, cat_top, frame)  # || ('.')__/ ||
# print(frame, cat_bottom, frame)  # ||     //\\ ||


# -----------------------------------------------------------------------------
#  Step 26
# -----------------------------------------------------------------------------
# Task: Finish the cat photo's frame by adding two more print() calls, one
# above the cat and one below it. Each should concatenate two frame variables
# with a string of 10 equals signs in between.

# # Python program to display a photo gallery in the terminal
# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# frame = '||'
#
# cat_top = '(\'.\')__/'
# cat_bottom = '    //\\\\'
#
# print(frame + '=============' + frame)
# print(frame, person_face, person_face, frame)
# print(frame, person_arms, person_arms, frame)
# print(frame, person_legs, person_legs, frame)
# print(frame + '=============' + frame)
#
# print(frame + '==========' + frame)  # ||==========||
# print(frame, cat_top, frame)
# print(frame, cat_bottom, frame)
# print(frame + '==========' + frame)  # ||==========||


# -----------------------------------------------------------------------------
#  Step 27
# -----------------------------------------------------------------------------
# You are done with two photos!
#
# Task: To help keep track of your code, add a comment with People photo as its
# text above the print() calls that display the two people, and another with
# Cat photo as its text above the print() calls that display the cat. As a
# reminder, comments start with the hash symbol (#).

# # Python program to display a photo gallery in the terminal
# print('Welcome to my Python Photo Gallery')
#
# person_face = '(^_^)'
# person_arms = '>-|-<'
# person_legs = '_/ \_'
#
# frame = '||'
#
# cat_top = '(\'.\')__/'
# cat_bottom = '    //\\\\'
#
# # People photo
# print(frame + '=============' + frame)
# print(frame, person_face, person_face, frame)
# print(frame, person_arms, person_arms, frame)
# print(frame, person_legs, person_legs, frame)
# print(frame + '=============' + frame)
#
# # Cat photo
# print(frame + '==========' + frame)
# print(frame, cat_top, frame)
# print(frame, cat_bottom, frame)
# print(frame + '==========' + frame)


# =============================================================================
#  Final solution (uncommented so you can run this file)
# =============================================================================

# Python program to display a photo gallery in the terminal

# print() is a function that displays text in the terminal. The quotes mark
# where the string starts and ends, so they are not displayed.
print('Welcome to my Python Photo Gallery')

# --- The pieces of each picture ---
# The = operator stores each string in a variable, so it can be used again.
person_face = '(^_^)'
person_arms = '>-|-<'
# \\ is an escape sequence that displays one backslash. The steps above use a
# single \ here: the output is the same, but newer Python versions warn.
person_legs = '_/ \\_'

frame = '||'

# \' puts an apostrophe inside the string without ending the string.
cat_top = '(\'.\')__/'
# Four spaces line the legs up, and each \\ displays one backslash.
cat_bottom = '    //\\\\'

# People photo
# + joins strings with no space between them (concatenation), which gives a
# solid line for the top and bottom of the frame.
print(frame + '=============' + frame)
# Commas pass several values to print(), which puts a space between them.
print(frame, person_face, person_face, frame)
print(frame, person_arms, person_arms, frame)
print(frame, person_legs, person_legs, frame)
print(frame + '=============' + frame)

# Cat photo
# This frame uses 10 equals signs instead of 13, because the cat is narrower.
print(frame + '==========' + frame)
print(frame, cat_top, frame)
print(frame, cat_bottom, frame)
print(frame + '==========' + frame)

# Expected output:
# Welcome to my Python Photo Gallery
# ||=============||
# || (^_^) (^_^) ||
# || >-|-< >-|-< ||
# || _/ \_ _/ \_ ||
# ||=============||
# ||==========||
# || ('.')__/ ||
# ||     //\\ ||
# ||==========||
