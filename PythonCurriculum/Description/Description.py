# =============================================================================
#  What Is Python, and What Are Some Common Uses in the Industry?
# =============================================================================
#
# Python is a general-purpose programming language known for its simplicity
# and ease of use. Its short, readable syntax and its flexibility in solving
# many different kinds of problems have made it one of the most popular
# programming languages in the world. That's also why it's often recommended
# as a first language.


# -----------------------------------------------------------------------------
#  Data Science
# -----------------------------------------------------------------------------
# Python is widely used to work with data. Data scientists use it to clean up
# messy information, calculate statistics, find patterns, create charts, and
# much more.


# -----------------------------------------------------------------------------
#  Machine Learning
# -----------------------------------------------------------------------------
# Python is also the most common language for building and training machine
# learning models. These are the kinds of systems behind image recognition,
# product recommendations, and chatbots.


# -----------------------------------------------------------------------------
#  Web Development
# -----------------------------------------------------------------------------
# In web development, Python is often used for the server side of a website.
# This is the part that runs behind the scenes, handling tasks like user
# accounts, form submissions, and saving information. Many social media
# platforms, like Instagram and Pinterest, use Python on the back end.


# -----------------------------------------------------------------------------
#  Cybersecurity
# -----------------------------------------------------------------------------
# Cybersecurity professionals and ethical hackers use Python to detect
# vulnerabilities and malware, build automated security scans, and analyze
# threats.


# -----------------------------------------------------------------------------
#  Embedded Systems and IoT
# -----------------------------------------------------------------------------
# Python runs well on microcomputers like the Raspberry Pi and other
# MicroPython-compatible boards, so you can build all kinds of IoT projects,
# such as smart home devices and weather monitoring stations.


# -----------------------------------------------------------------------------
#  DevOps
# -----------------------------------------------------------------------------
# In DevOps, Python is widely used for writing CI/CD scripts and managing
# infrastructure across development pipelines. It's also commonly used to
# build back-end services and internal APIs.


# -----------------------------------------------------------------------------
#  Testing and System Administration
# -----------------------------------------------------------------------------
# In software testing, Python is used to create reliable test suites, while
# system administrators rely on Python for server monitoring, log management,
# and system-level tasks.


# -----------------------------------------------------------------------------
#  Automation
# -----------------------------------------------------------------------------
# Finally, one of Python's biggest strengths is automation. You can write
# simple scripts to handle repetitive tasks like extracting data from
# spreadsheets, sending emails, and working with files on your local machine.
#
# Python is a very powerful language, yet it's easy to learn. From simple
# automation scripts to large-scale, industrial-level applications, you can
# use Python for just about anything.


# =============================================================================
#  Review Questions
# =============================================================================

# Q1: How do data scientists use Python?
# A:  To clean up messy information, calculate statistics, find patterns, and
#     create charts.

# Q2: How is Python used in embedded systems and IoT?
# A:  It runs on microcomputers like the Raspberry Pi and compatible boards.

# Q3: What part of a website is Python used for in web development?
# A:  The server side, handling tasks like user accounts, form submissions,
#     and saving information.


# =============================================================================
#  Mini Program: Colorful Welcome Message
# =============================================================================
# This program welcomes you to Python and lists the uses from this lesson,
# each one in color. It also shows how short and readable Python code is.
#
# The colors come from ANSI codes: special text that the terminal reads as an
# instruction instead of showing it. For example, '\033[32m' means "switch to
# green" and '\033[0m' means "go back to normal".
#
# The code below is left uncommented so you can run this file.

# Save each color code in a variable, so we can use a readable name instead of
# the code. (You will learn about variables in the next lesson.)
BOLD = '\033[1m'
RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
PURPLE = '\033[35m'
CYAN = '\033[36m'
RESET = '\033[0m'  # Turns the color off again

# print() shows text in the terminal. The + sign joins the pieces together:
# turn the color on, show the text, then turn the color off.
print(BOLD + GREEN + 'Welcome to Python!' + RESET)  # Welcome to Python!
print('Here is what you can do with it:')  # Here is what you can do with it:

print(RED + '* Data Science' + RESET)         # * Data Science
print(YELLOW + '* Machine Learning' + RESET)  # * Machine Learning
print(GREEN + '* Web Development' + RESET)    # * Web Development
print(CYAN + '* Cybersecurity' + RESET)       # * Cybersecurity
print(BLUE + '* Embedded Systems and IoT' + RESET)
# * Embedded Systems and IoT
print(PURPLE + '* DevOps' + RESET)            # * DevOps
print(RED + '* Testing and System Administration' + RESET)
# * Testing and System Administration
print(YELLOW + '* Automation' + RESET)        # * Automation

print(BOLD + CYAN + 'Happy coding!' + RESET)  # Happy coding!
