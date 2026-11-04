#What are String Concatenation and String Interpolation?
#When working with strings combining different pieces of text together is a common operation
#you often find yourself dealing with

#Concatenating Stings
#In python you can combine multiple strings together with the plus (+) operatior. This process is called
#string concatenation. Heres how to concatenate two strings with the plus operator:

#my_str_1 = 'Hello'
#my_str_2 = "World"

#str_plus_str = my_str_1 + ' ' + my_str_2
#print(str_plus_str) #Hello World

#Repeating Stings
#You can repeat a string by multiplying an integer using the * operator. The string is repeated the specified
#number of times:

#sound = 'ha'
#repeated_sound = sound * 3
#print(repeated_sound) #hahaha

#Concatenating Strings with numbers
#Concatenation only works with strings if You Try to concatenate a string with a number, you'll get a TyperError:
# name = 'Jonh Doe'
# age = 26

# name_and_age = name + age # TypeError: can only concatenate str (not "int") to str

#This happen because Python does not automatically convert other data types like integers into strings
#When you concatenate them. To fix that you can convert the number into a string with the built-in str()
#function which returns the string representation of the given value without modifying the original value:

#name = 'John Doe'
#age = 26

#name_and_age = name + str(age)
#print(name_and_age) #John Doe26

#You can also use the augmented assigment operator for concatenation This is represented by a plus and equals sing (+=),
#and performs both concatenation and assignment in one step. Here it is action

#name = 'jonh Doe'
#age = 26

#name_and_age = name #Start with the name
#name_and_age += str(age) #Append the age as string

#print(name_and_age) #jonh Doe26

#String Interpolation
#The process of inserting variables and expression into a string is called interpolation.
#Python has a category of string called f-strings (short for formatted strings literals), which allows
#you to handle interpolation with a compact and readable syntax. Here's an example:

name = 'Jonh Doe'
age = 26

name_and_age = f'my name {name} and i am {age} years old'
print(name_and_age) #My name is john Doe and I am 26 yeards old

num1 = 5
num2 = 10
print(f'The sum of {num1} and {num2} is {num1 + num2}')
# The sum of 5 and 10 is 15

#Note how you dont need to convert non-string types with the str() function. In the example above, the value of the age
#num1 and num2 variables is converted under the hood into a string during the interporlation process.

#What Operators can you use to concatenate strings in Python
# By using + operator

#What does the str() function do?
# It returns a string version of the given value

#What is strings interpolation?
# The process of inserting variables and expressions into a string