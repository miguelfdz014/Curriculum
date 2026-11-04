#How Does the Print Function Work?

#The terminal is the area where you can see text output from a program. Python includes
# print() as a built-in function, which means you can use it without defining it yourself. The
# print() function sends text and other values to the terminal. Let's take a closer look at
# how it works.

#A common first program displays Hello World! in the terminal. You can write this program in Python with
#the print function.

#To do that, you just need to put the string Hello World! in between the opening and closing parentheses you use
#to call the print function.

print("Hello World!") #Hello World!

#Remember that strings are sequences of characters surrounded by either single (') or double (")
#quotation marks.

#In the print('Hello World!') example, the string 'Hello World!' is an argument passed to the print function. You can also
#use the print function to show multiple values, or arguments, at once by separating them with commas. For example:

print("My favorite colors are", "blue", "green", "red") #Output: My favorite colors are blue green red

#Python automatically adds a space between each item when you separate them with commas.
#This is helpful when you want to print several pieces of information together.

#Why does the following code print all the values on the same line with spaces?
#print('My favorite colors are', 'blue', 'green', 'red')

#Because separating values with commas in print() adds spaces between them.

#What would the output of the following code be?
# print('Hello', 'world!')

#Hello world!

#What is the purpose of the quotation marks around Hello world! in the following code?
# print('Hello world!')

#They define a string to be printed by the print() function.
