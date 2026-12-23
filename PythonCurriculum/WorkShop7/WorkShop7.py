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

# def caesar(text, shift):
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(
#         alphabet + alphabet.upper(),
#         shifted_alphabet + shifted_alphabet.upper()
#     )
#     return text.translate(translation_table)
#
#
# encrypted_text = caesar('freeCodeCamp', 3)
# print(encrypted_text)  # iuhhFrghFdps


# -----------------------------------------------------------------------------
#  Step 16
# -----------------------------------------------------------------------------
# Now that you've implemented the basic functionality of the cipher, it's
# time to add some validation. For that, you'll need an if statement.
#
# Task: At the beginning of your function body, create an if statement. For
# now, use True as the condition. Within the if statement body, return the
# string Shift must be an integer value.

# def caesar(text, shift):
#     if True:
#         return 'Shift must be an integer value.'
#
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(
#         alphabet + alphabet.upper(),
#         shifted_alphabet + shifted_alphabet.upper()
#     )
#     return text.translate(translation_table)
#
#
# encrypted_text = caesar('freeCodeCamp', 3)
# print(encrypted_text)  # Shift must be an integer value.


# -----------------------------------------------------------------------------
#  Step 17
# -----------------------------------------------------------------------------
# Task: Replace the current condition of your if statement with an
# isinstance() call. Pass in shift as the first argument and int as the
# second argument.

# def caesar(text, shift):
#     if isinstance(shift, int):
#         return 'Shift must be an integer value.'
#
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(
#         alphabet + alphabet.upper(),
#         shifted_alphabet + shifted_alphabet.upper()
#     )
#     return text.translate(translation_table)
#
#
# encrypted_text = caesar('freeCodeCamp', 3)
# print(encrypted_text)  # Shift must be an integer value.


# -----------------------------------------------------------------------------
#  Step 18
# -----------------------------------------------------------------------------
# The not operator reverses a boolean value. It changes True to False and
# False to True:
#
#     print(not True)   # False
#     print(not False)  # True
#
# Task: Use the not operator to fix the condition of the if statement, so
# that your function returns Shift must be an integer value. only when shift
# is not an integer.

# def caesar(text, shift):
#     if not isinstance(shift, int):
#         return 'Shift must be an integer value.'
#
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(
#         alphabet + alphabet.upper(),
#         shifted_alphabet + shifted_alphabet.upper()
#     )
#     return text.translate(translation_table)
#
#
# encrypted_text = caesar('freeCodeCamp', 3)
# print(encrypted_text)  # iuhhFrghFdps


# -----------------------------------------------------------------------------
#  Step 19
# -----------------------------------------------------------------------------
# Python treats booleans as a special kind of integer: True behaves like 1
# and False behaves like 0. This means that isinstance() treats boolean
# values as integers:
#
#     print(isinstance(True, int))   # True
#     print(isinstance(False, int))  # True
#
# Because of this, your function currently accepts True and False as shift
# values.
#
# Task: Use the or operator to add a second condition to your if statement
# that checks if shift is a boolean, with isinstance(shift, bool). This way,
# your function also returns Shift must be an integer value. when shift is
# True or False.

# def caesar(text, shift):
#     if not isinstance(shift, int) or isinstance(shift, bool):
#         return 'Shift must be an integer value.'
#
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(
#         alphabet + alphabet.upper(),
#         shifted_alphabet + shifted_alphabet.upper()
#     )
#     return text.translate(translation_table)
#
#
# encrypted_text = caesar('freeCodeCamp', 3)
# print(encrypted_text)  # iuhhFrghFdps


# -----------------------------------------------------------------------------
#  Step 20
# -----------------------------------------------------------------------------
# A negative or zero shift should not be accepted by your function.
#
# Task: After your first if statement, create another if statement that
# checks if shift is less than 1 and returns the string Shift must be a
# positive integer.

# def caesar(text, shift):
#     if not isinstance(shift, int) or isinstance(shift, bool):
#         return 'Shift must be an integer value.'
#
#     if shift < 1:
#         return 'Shift must be a positive integer.'
#
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(
#         alphabet + alphabet.upper(),
#         shifted_alphabet + shifted_alphabet.upper()
#     )
#     return text.translate(translation_table)
#
#
# encrypted_text = caesar('freeCodeCamp', 3)
# print(encrypted_text)  # iuhhFrghFdps


# -----------------------------------------------------------------------------
#  Step 21
# -----------------------------------------------------------------------------
# As you've already verified, the shift passed to encrypt the text should be
# a positive integer. It also cannot exceed 25, the last index of alphabet.
#
# Task: Add a second condition to the if statement that checks if shift is
# greater than 25. Remember that the logical OR in Python is written with
# the or operator. Also update the returned message to Shift must be an
# integer between 1 and 25.

# def caesar(text, shift):
#     if not isinstance(shift, int) or isinstance(shift, bool):
#         return 'Shift must be an integer value.'
#
#     if shift < 1 or shift > 25:
#         return 'Shift must be an integer between 1 and 25.'
#
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(
#         alphabet + alphabet.upper(),
#         shifted_alphabet + shifted_alphabet.upper()
#     )
#     return text.translate(translation_table)
#
#
# encrypted_text = caesar('freeCodeCamp', 3)
# print(encrypted_text)  # iuhhFrghFdps


# -----------------------------------------------------------------------------
#  Step 22
# -----------------------------------------------------------------------------
# Python allows you to give a parameter a default value, which creates a
# function that can be called with fewer arguments, or with none at all.
# Here's a function with a name parameter that has a default value:
#
#     def greet(name='Polly'):
#         return 'Hello ' + name
#
#     print(greet())  # Hello Polly
#
# Task: Add a third parameter named encrypt to your caesar function and give
# it a default value of True.

# def caesar(text, shift, encrypt=True):
#     if not isinstance(shift, int) or isinstance(shift, bool):
#         return 'Shift must be an integer value.'
#
#     if shift < 1 or shift > 25:
#         return 'Shift must be an integer between 1 and 25.'
#
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(
#         alphabet + alphabet.upper(),
#         shifted_alphabet + shifted_alphabet.upper()
#     )
#     return text.translate(translation_table)
#
#
# encrypted_text = caesar('freeCodeCamp', 3)
# print(encrypted_text)  # iuhhFrghFdps


# -----------------------------------------------------------------------------
#  Step 23
# -----------------------------------------------------------------------------
# You are going to use the parameter added in the previous step to decide
# whether the function should encrypt the text passed to it (the default
# behavior, encrypt=True) or decrypt an encrypted message.
#
# Task: Create an if statement that checks if encrypt is not truthy. Within
# the new if statement, set shift to -shift. This makes the shift go in the
# opposite direction from the encryption process.

# def caesar(text, shift, encrypt=True):
#     if not isinstance(shift, int) or isinstance(shift, bool):
#         return 'Shift must be an integer value.'
#
#     if shift < 1 or shift > 25:
#         return 'Shift must be an integer between 1 and 25.'
#
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#
#     if not encrypt:
#         shift = -shift
#
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(
#         alphabet + alphabet.upper(),
#         shifted_alphabet + shifted_alphabet.upper()
#     )
#     return text.translate(translation_table)
#
#
# encrypted_text = caesar('freeCodeCamp', 3)
# print(encrypted_text)  # iuhhFrghFdps


# -----------------------------------------------------------------------------
#  Step 24
# -----------------------------------------------------------------------------
# Task: Declare two functions named encrypt and decrypt, both with text and
# shift parameters. You'll use encrypt for encryption and decrypt for
# decryption, which gives each action a descriptive name. From both new
# functions, return a caesar call that passes in text and shift. In decrypt,
# also pass False as the third argument.

# def caesar(text, shift, encrypt=True):
#     if not isinstance(shift, int) or isinstance(shift, bool):
#         return 'Shift must be an integer value.'
#
#     if shift < 1 or shift > 25:
#         return 'Shift must be an integer between 1 and 25.'
#
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#
#     if not encrypt:
#         shift = -shift
#
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(
#         alphabet + alphabet.upper(),
#         shifted_alphabet + shifted_alphabet.upper()
#     )
#     return text.translate(translation_table)
#
#
# def encrypt(text, shift):
#     return caesar(text, shift)
#
#
# def decrypt(text, shift):
#     return caesar(text, shift, False)
#
#
# encrypted_text = caesar('freeCodeCamp', 3)
# print(encrypted_text)  # iuhhFrghFdps


# -----------------------------------------------------------------------------
#  Step 25
# -----------------------------------------------------------------------------
# Task: It's time to test the encrypt function. Using the same arguments,
# replace your caesar call with a call to encrypt. You'll see the same output
# in the terminal.

# def caesar(text, shift, encrypt=True):
#     if not isinstance(shift, int) or isinstance(shift, bool):
#         return 'Shift must be an integer value.'
#
#     if shift < 1 or shift > 25:
#         return 'Shift must be an integer between 1 and 25.'
#
#     alphabet = 'abcdefghijklmnopqrstuvwxyz'
#
#     if not encrypt:
#         shift = -shift
#
#     shifted_alphabet = alphabet[shift:] + alphabet[:shift]
#     translation_table = str.maketrans(
#         alphabet + alphabet.upper(),
#         shifted_alphabet + shifted_alphabet.upper()
#     )
#     return text.translate(translation_table)
#
#
# def encrypt(text, shift):
#     return caesar(text, shift)
#
#
# def decrypt(text, shift):
#     return caesar(text, shift, False)
#
#
# encrypted_text = encrypt('freeCodeCamp', 3)
# print(encrypted_text)  # iuhhFrghFdps


# -----------------------------------------------------------------------------
#  Step 26
# -----------------------------------------------------------------------------
# Now you are going to test the decrypt function.
#
# Task: Replace the value assigned to encrypted_text with the string
# Pbhentr vf sbhaq va hayvxryl cynprf. which is a message to decrypt. Then
# declare a variable named decrypted_text and assign it a call to decrypt,
# with encrypted_text as its first argument and a shift of 13 as the second
# argument. Finally, print decrypted_text in the terminal.
#
# With that, the Caesar cipher is complete!


# =============================================================================
#  Final solution (uncommented so you can run this file)
# =============================================================================

# --- The cipher ---
# caesar() moves every letter of text by shift places in the alphabet.
# encrypt has a default value (True), so callers can leave it out.
def caesar(text, shift, encrypt=True):
    # Validation 1: isinstance() checks the type. bool is a kind of int in
    # Python, so True and False are turned away separately with `or`.
    if not isinstance(shift, int) or isinstance(shift, bool):
        # return ends the function early, so the lines below are skipped.
        return 'Shift must be an integer value.'

    # Validation 2: the shift has to fit inside the 26-letter alphabet.
    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    # To decrypt, move the letters the other way: a negative shift.
    if not encrypt:
        shift = -shift

    # Slicing: the letters from index shift to the end, then the letters
    # before index shift, joined with +. A negative shift slices from the
    # end, which is what makes decryption work.
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    # str.maketrans() builds a table that pairs each letter with its shifted
    # letter. Adding .upper() versions handles capital letters too.
    translation_table = str.maketrans(
        alphabet + alphabet.upper(),
        shifted_alphabet + shifted_alphabet.upper()
    )
    # translate() swaps every letter using the table. Spaces and
    # punctuation are not in the table, so they stay the same.
    return text.translate(translation_table)


# --- Helper functions with descriptive names ---
# Each one just calls caesar() and returns what it gives back.
def encrypt(text, shift):
    return caesar(text, shift)


def decrypt(text, shift):
    # encrypt=False is a keyword argument: it names the parameter it sets.
    return caesar(text, shift, encrypt=False)


# --- Decrypt a secret message ---
encrypted_text = 'Pbhentr vf sbhaq va hayvxryl cynprf.'
print(encrypted_text)
decrypted_text = decrypt(encrypted_text, 13)
print(decrypted_text)

# Expected output:
# Pbhentr vf sbhaq va hayvxryl cynprf.
# Courage is found in unlikely places.
