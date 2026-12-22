# =============================================================================
#  Workshop 7: Build a Caesar Cipher
# =============================================================================


# -----------------------------------------------------------------------------
#  Step 1
# -----------------------------------------------------------------------------
# In this workshop, you will create a program that implements a Caesar
# cipher, an encryption method that shifts letters in the alphabet to encode
# messages.
#
# Task: Start by creating a variable called shift and assign the value 5 to
# your new variable.

# shift = 5


# -----------------------------------------------------------------------------
#  Step 2
# -----------------------------------------------------------------------------
# Task: Declare another variable called alphabet and assign the string
# abcdefghijklmnopqrstuvwxyz to this variable.

# alphabet = 'abcdefghijklmnopqrstuvwxyz'
# shift = 5


# -----------------------------------------------------------------------------
#  Step 3
# -----------------------------------------------------------------------------
# A Caesar cipher encrypts text by replacing each letter of the plaintext with
# a letter a fixed number of positions later in the alphabet. For example,
# with a shift of 5, a would be replaced by f, b by g, and so on.
#
# To implement this cipher, you'll need to create a new version of your
# alphabet that starts at the position indicated by the shift. As you learned
# in previous lessons, you can extract part of a string using string slicing:
#
#     fcc = 'freeCodeCamp'
#     print(fcc[8:])  # Camp
#
# Task: Create a variable named shifted_alphabet and use the slicing syntax
# to assign it the portion of alphabet that starts at the index of shift.
# Then call the built-in print() function to print shifted_alphabet on the
# terminal and look at the result.

# alphabet = 'abcdefghijklmnopqrstuvwxyz'
# shift = 5
# shifted_alphabet = alphabet[shift:]
# print(shifted_alphabet)  # fghijklmnopqrstuvwxyz


# -----------------------------------------------------------------------------
#  Step 4
# -----------------------------------------------------------------------------
# As you can see from the output, the shifted alphabet starts at the letter f
# because shift has the value 5. But now the first five letters of the
# alphabet (a, b, c, d and e) are missing from the shifted alphabet.
#
# As a reminder, sentence[start:stop] returns the characters of sentence from
# position start (included) to stop (excluded).
#
# Task: Use the + operator to concatenate the missing letters,
# alphabet[:shift], to alphabet[shift:].

# alphabet = 'abcdefghijklmnopqrstuvwxyz'
# shift = 5
# shifted_alphabet = alphabet[shift:] + alphabet[:shift]
# print(shifted_alphabet)  # fghijklmnopqrstuvwxyzabcde


# -----------------------------------------------------------------------------
#  Step 5
# -----------------------------------------------------------------------------
# Task: Now that you have your entire shifted alphabet, remove the
# print(shifted_alphabet) call.

# alphabet = 'abcdefghijklmnopqrstuvwxyz'
# shift = 5
# shifted_alphabet = alphabet[shift:] + alphabet[:shift]


# -----------------------------------------------------------------------------
#  Step 6
# -----------------------------------------------------------------------------
# The str.maketrans() method takes two strings of equal length and returns a
# translation table that maps each character of the first string to the
# corresponding character of the second string. Each character in the
# translation table is stored as a Unicode ordinal: a number that uniquely
# identifies the character.
#
#     lower_chars = 'abc'
#     upper_chars = 'ABC'
#
#     table = str.maketrans(lower_chars, upper_chars)
#     print(table)  # {97: 65, 98: 66, 99: 67}
#
# You'll learn more about the type of structure returned by str.maketrans()
# later on in the curriculum.
#
# Task: Create a translation table that maps the characters in alphabet to
# the characters in shifted_alphabet, and assign it to a variable named
# translation_table.

# alphabet = 'abcdefghijklmnopqrstuvwxyz'
# shift = 5
# shifted_alphabet = alphabet[shift:] + alphabet[:shift]
# translation_table = str.maketrans(alphabet, shifted_alphabet)


# -----------------------------------------------------------------------------
#  Step 7
# -----------------------------------------------------------------------------
# Task: Declare a new variable named text and assign it the string
# hello world. This will be the message to encrypt.

# alphabet = 'abcdefghijklmnopqrstuvwxyz'
# shift = 5
# shifted_alphabet = alphabet[shift:] + alphabet[:shift]
# translation_table = str.maketrans(alphabet, shifted_alphabet)
# text = 'hello world'


# -----------------------------------------------------------------------------
#  Step 8
# -----------------------------------------------------------------------------
# The translate() method takes as an argument the translation table
# generated by str.maketrans(). It is called on a string and returns a copy
# of the original string where the characters have been replaced based on
# the translation table:
#
#     t = str.maketrans('lk', 'br')
#     sentence = 'The tent gave in to the leaks.'
#
#     print(sentence.translate(t))  # The tent gave in to the bears.
#
# Task: Call the translate() method on text, passing in translation_table as
# the argument, and assign the result to a variable named encrypted_text.

# alphabet = 'abcdefghijklmnopqrstuvwxyz'
# shift = 5
# shifted_alphabet = alphabet[shift:] + alphabet[:shift]
# translation_table = str.maketrans(alphabet, shifted_alphabet)
# text = 'hello world'
# encrypted_text = text.translate(translation_table)


# -----------------------------------------------------------------------------
#  Step 9
# -----------------------------------------------------------------------------
# Task: Now print encrypted_text to see the output in the terminal.

# alphabet = 'abcdefghijklmnopqrstuvwxyz'
# shift = 5
# shifted_alphabet = alphabet[shift:] + alphabet[:shift]
# translation_table = str.maketrans(alphabet, shifted_alphabet)
# text = 'hello world'
# encrypted_text = text.translate(translation_table)
# print(encrypted_text)  # mjqqt btwqi


# -----------------------------------------------------------------------------
#  Step 10
# -----------------------------------------------------------------------------
# As you can see from the output, the message has been encrypted. Next, you
# will make your code reusable so that it can encrypt different messages.
#
# For that, you need to create a function. As a reminder, here's how to
# create a function named spam that prints Spam! on the terminal:
#
#     def spam():
#         print('Spam!')
#
# Task: Create a function named caesar and put all of your existing code
# within the function body. Pay attention to keep the same indentation level
# for all of the lines within the function body.

# def caesar():
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#     shift = 5
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(alphabet, shifted_alphabet)
#     text = 'hello world'
#     encrypted_text = text.translate(translation_table)
#     print(encrypted_text)


# -----------------------------------------------------------------------------
#  Step 11
# -----------------------------------------------------------------------------
# As you learned in a previous lesson, functions can have parameters, which
# are variables that can be referenced within the function. Here's a sum
# function with two parameters, num1 and num2:
#
#     def sum(num1, num2):
#         print(num1 + num2)
#
# The message to encrypt and the shift are still hardcoded in your function.
#
# Task: Give your function two parameters named text and shift, and delete
# the declarations of both the text and shift variables from the caesar
# function body.

# def caesar(text, shift):
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(alphabet, shifted_alphabet)
#     encrypted_text = text.translate(translation_table)
#     print(encrypted_text)


# -----------------------------------------------------------------------------
#  Step 12
# -----------------------------------------------------------------------------
# Task: Now test the caesar function by calling it with the string
# freeCodeCamp and the number 3 as the arguments. Assign the function call
# to a variable named encrypted_text.

# def caesar(text, shift):
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(alphabet, shifted_alphabet)
#     encrypted_text = text.translate(translation_table)
#     print(encrypted_text)
#
#
# encrypted_text = caesar('freeCodeCamp', 3)  # iuhhCrghCdps


# -----------------------------------------------------------------------------
#  Step 13
# -----------------------------------------------------------------------------
# Now your code is reusable. However, the caesar function prints a message on
# the terminal and gives back None by default.
#
# Task: To prove it, print encrypted_text at the end of your code.

# def caesar(text, shift):
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(alphabet, shifted_alphabet)
#     encrypted_text = text.translate(translation_table)
#     print(encrypted_text)
#
#
# encrypted_text = caesar('freeCodeCamp', 3)  # iuhhCrghCdps
# print(encrypted_text)  # None


# -----------------------------------------------------------------------------
#  Step 14
# -----------------------------------------------------------------------------
# In a previous lesson, you learned that the return statement is used to
# return a value from a function so that you can use it elsewhere in your
# code:
#
#     def spam():
#         return 'Spam!'
#
# Task: Remove the print(encrypted_text) call from your function. Then
# delete the declaration of the encrypted_text variable and directly return
# text.translate(translation_table) from your function.

# def caesar(text, shift):
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(alphabet, shifted_alphabet)
#     return text.translate(translation_table)
#
#
# encrypted_text = caesar('freeCodeCamp', 3)
# print(encrypted_text)  # iuhhCrghCdps


# -----------------------------------------------------------------------------
#  Step 15
# -----------------------------------------------------------------------------
# You might have noticed that, although the message is encrypted, the
# uppercase characters have been left untouched. This happens because the
# translation table does not include uppercase letters.
#
# To fix it, you need to modify the strings passed to your str.maketrans()
# call using the upper() method:
#
#     greet = 'Hello'
#     print(greet.upper())  # HELLO
#
# Task: Update your str.maketrans() call by concatenating to each argument
# the uppercase version of the argument itself.
#
# Note: This step's code is left uncommented so you can run this file.

# caesar() takes the message to encrypt (text) and how many places to move
# each letter (shift), and returns the encrypted message.
def caesar(text, shift):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    # Slicing: the letters from index shift to the end, then the letters
    # before index shift, joined with +.
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    # alphabet.upper() gives 'ABC...Z', so the table now maps uppercase
    # letters too: a -> d and A -> D when shift is 3.
    translation_table = str.maketrans(
        alphabet + alphabet.upper(),
        shifted_alphabet + shifted_alphabet.upper()
    )
    # translate() returns a new string with every letter swapped using the
    # table. Characters not in the table (spaces, digits) stay the same.
    return text.translate(translation_table)


encrypted_text = caesar('freeCodeCamp', 3)
print(encrypted_text)  # iuhhFrghFdps
