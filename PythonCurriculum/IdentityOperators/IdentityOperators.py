# =============================================================================
#  How Do Identity Operators Work?
# =============================================================================
#
# In Python, variables are names that refer to objects. Identity operators
# check whether two operands refer to the same object. The is operator returns
# True if they do and False otherwise. The is not operator returns the
# opposite result.


# -----------------------------------------------------------------------------
#  Identity vs. Equality
# -----------------------------------------------------------------------------
# Identity differs from equality. The == and != operators compare values,
# while is and is not compare object identity. Use the equality operators when
# comparing number or string values.


# -----------------------------------------------------------------------------
#  None, True and False
# -----------------------------------------------------------------------------
# None represents the absence of a value. It is the only value of the
# NoneType data type.
#
# Three objects you can check with identity operators are None, True and
# False. Each is a singleton, meaning there is exactly one object for each.


# -----------------------------------------------------------------------------
#  Checking for None
# -----------------------------------------------------------------------------
# You can use is None to check whether a value is missing, or is not None to
# check whether it is present:

# response = None
# print(response is None)      # True
# print(response is not None)  # False

# None is falsy, but it is not the same object as False. For example, a
# response could be True for yes, False for no, or None if no answer was
# given:

# response = False
# if response is None:
#     print('No answer yet')
# else:
#     print('An answer was given')  # An answer was given

# Using if not response instead would treat both False and None alike. The
# identity check distinguishes a negative answer from a missing answer.


# -----------------------------------------------------------------------------
#  Checking for True and False
# -----------------------------------------------------------------------------
# You can also use identity checks specifically for the boolean objects:

# response = False
#
# print(response is True)      # False
# print(response is False)     # True
# print(response is not None)  # True

# These checks ask whether response is exactly True, exactly False, or an
# object other than None. They do not simply test truthiness.
#
# For ordinary boolean flags, use a direct truth test such as if is_ready or
# if not is_ready. Use is True or is False only when you specifically need to
# distinguish the boolean objects from other possible values, as with a
# response that can also be None.


# =============================================================================
#  Review Questions
# =============================================================================

# Q1: What does the is operator check?
# A:  Whether two operands refer to the same object.

# Q2: What will the following code output?
#
#     response = False
#
#     print(response is False)
#     print(response is not None)
#
# A:  True, followed by True.

# Q3: A variable named response contains True for yes, False for no, or None
#     for no answer. Which condition checks only for a missing answer?
# A:  response is None


# =============================================================================
#  Mini Program: Survey Answer Checker
# =============================================================================
# This program checks two survey answers: one is missing and one is "no". It
# proves that None and False are different, and that "is" and == do not ask
# the same question.
#
# The code below is left uncommented so you can run this file.

first_answer = None    # The person did not answer
second_answer = False  # The person answered "no"

# "not" cannot tell them apart, because None and False are both falsy.
print(not first_answer, not second_answer)  # True True

# "is None" can tell them apart: only the first answer is missing.
print(first_answer is None, second_answer is None)  # True False

if second_answer is not None:
    print('The second person answered')  # The second person answered

# These two lists look the same, but they are two separate objects.
list_a = [1, 2]
list_b = [1, 2]
print('Same value?', list_a == list_b)   # Same value? True
print('Same object?', list_a is list_b)  # Same object? False

# This does not copy the list. It gives the same list a second name.
list_c = list_a
print('Same object now?', list_a is list_c)  # Same object now? True
