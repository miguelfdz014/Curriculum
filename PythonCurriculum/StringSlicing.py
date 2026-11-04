#What is String and How Does it Work?
#In a previous lesson, you learned how each character in a string can be identified by its index (starting from zero), and accessed
#using the bracket notation:

#my_str = "Hello world"

#print(my_str[0]) #H
#print(my_str[6]) #w
#print(my_str[-1]) #d

#string[start:stop]

#if you want to extract characters from a certain index to another, you just separate start and stop indices with a colon:

#my_str = 'Hello world'
#print(my_str[1:4]) #ell

#Note that the stop index is non-inclusive, so [1:4] just extracted the characters from index 1, and up to, but not
#including, the character at index 4.

#You can also ommit the start and stop indices, and phyton will default to 0 or the end of the string, respectively. For
#example heres what happens if you omit the start index:

#my_str = 'Hello world'
#print(my_str[:7]) # Hello w

#This extracts everything from index 0 up to (but not including) the character at index 7. And here's what happens if
#you omit the stop index

#my_str = 'hello world'
#print(my_str[8:]) # rld

#This extracts everyting from the character at index 8 untild the end of the string.
#Note that slicing a string does not modify the original string:

#my_str = "Hello world"
#print(my_str[8:]) # rld
#print(my_str) #Hello World

#You can also ommit both the start and stop indices, which will extract the whole string:

#my_str = 'Hello world'
#print(my_str[:]) #Hello World

#Apart from the start and stop indices, there's also an optional step parameter, which is
#use to specify the increment between each index in the slice

#Here the syntax for that:
#string[start:stop:step]

#my_str = 'Hello world'
#print(my_str[0:11:2]) #Hlowrd

#How [0:11:2] works: start at index 0, stop before index 11, and jump 2 indices each time.
#
# H   e   l   l   o       w   o   r   l   d
# 0   1   2   3   4   5   6   7   8   9   10
#
#Indices taken: 0, 2, 4, 6, 8, 10 -> H, l, o, w, r, d -> Hlowrd
#The space at index 5 counts as a character too, it just gets skipped.
#The next jump would be index 12, which is past the stop (11), so the slice ends.
#
#step 1 (default) takes every character: my_str[0:11] -> Hello world
#step 3 takes one, skips two:           my_str[0:11:3] -> Hlwl (indices 0, 3, 6, 9)
#Since the string has exactly 11 characters, my_str[::2] gives the same result -> Hlowrd

#A helpful trick you can do with the step parameter is to reverse a string by setting step to -1, and leaving start and stop blank:

my_str = 'Hello World'
print(my_str[::-1]) #dlrow olleH

#How [::-1] works: blank start and stop mean "the whole string", and a step of -1
#walks backward one character at a time, starting from the last character (d) to the first (H).

