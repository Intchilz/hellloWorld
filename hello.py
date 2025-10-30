#Basic hello world program in Python 
#This program prints "Hello, World!" to the console
#Also displays the date and time.

#importing datetime module so we can display current date and time
from datetime import datetime

#Basic function in python 
def hello_world():
    #Getting current date and time and removing microseconds for cleaner output
    #Saving it to a variable 'now'
    now = datetime.now().replace(microsecond=0)
    
    #Printing Hello World and current date and time using an f-string for formatting
    print(f"Hello, World!\n{now}")

#Calling the function to execute the code    
hello_world()