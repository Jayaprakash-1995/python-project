
# This program checks if a person is an adult based on their age.   
age = 20
if int(age) >= 18:
    print("I am an adult.")
else:
    print("I am not an adult.")

# Main function
def main():
    print("Hello, welcome to the age checker program!")
    if __name__ == "__main__":
        main()

# ask the user for their name
name = input("Please enter your name: ")
print(name)

# ask the user for their age
age = 20 # variable age is assigned a value of 20
print(age) #print the value of age


age_text = input("Age: ")  # input() returns a string
age = int(age_text) #age is converted to an integer using int() function
print(f"Next year you will be {age + 1}") #print the age of the user next year

for i in range(1,6): # range function to print numbers from 1 to 5
    print(i,end="   ")  # print numbers from 1 to 5 on the same line

for i in range(1,10): #range function to print numbers from 1 to 9
 
       print(i)
i = 1 # while loop to print numbers from 1 to 9
while i < 10:
    print(i)
    i += 1  
# for loop to print numbers from 1 to 9
 # if statement to check if i is equal to 3
  # break statement to exit the loop when i is equal to 3
  #  # print the value of i
    for i in range(1, 10):
        if i ==3: 
            break 
        print(i) 

        for i in range(1, 10): #  if statement to check if i is equal to 3
            if i == 3: # if i is equal to 3, the loop will skip the current iteration and move to the next iteration
                continue # continue statement to skip the current iteration when i is equal to 3
        
            print(i) # print the value of i


num = 20 # variable num is assigned a value of 20
num2 = 30 # variable num2 is assigned a value of 30

print("addition of two numbers is", num + num2) # addition of two numbers
print("subtraction of two numbers is", num - num2) # subtraction of two numbers
print("multiplication of two numbers is", num * num2) # multiplication of two numbers
print("division of two numbers is", num / num2) # division of two numbers   


fruits = ["apple", "banana", "cherry"] # list of fruits
for i in fruits # for loop to print the fruits in the list
    print(i) # print the value of i 

# identity operator is used to compare the memory location of two objects. It returns True if both objects have the same memory location, otherwise it returns False
a =[10,20]
b=a

print(a is b) # True because both a and b point to the same object in memory
print(a is not b) # False because both a and b point to the same object in memory

name =input("Please enter your name: ") # ask the user for their name
print("your name is:",name) # print the name of the user

name ="JAYA PRAKASH"
AGE =25
print("My name is",name,"and my age is",AGE) # print the name and age of the user

num1 = input("Please enter a number: ") # ask the user for a number
num2 = input("Please enter another number: ") # ask the user for another number
result = int(num1) + int(num2) # add the two numbers
print("Total:", result) # print the result of adding the two numbers

name =input("Enter student name: ") # ask the user for their name
english = int(input("Enter English marks: ")) # ask the user for their English marks
maths = int(input("Enter Maths marks: ")) # ask the user for their Maths marks  
science = int(input("Enter Science marks: ")) # ask the user for their Science marks
total = english + maths + science # calculate the total mark
average = total / 3 # calculate the average marks
print("student name:",name)
print("Total marks:",total) # print the total marks
print("Average marks:",average) # print the average marks   




if __name__ == "__main__":
    main()

# example of a simple calculator 

a = float(input("Enter a number: "))  # enter the first number
b = float(input("Enter another number: ")) # enter the second number
operator = input("Enter an operator (+, -, *, /): ") #operation to perform
if operator == "+":  #operation to perform
    print(a + b) #print the result of addition
elif operator == "-": # when the operator is subtraction
    print(a - b) 
elif operator == "*":
    print(a * b)
elif operator == "/":
        print(a / b)
else:
    print("Invalid operator.")

    celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("fahrenheit:", fahrenheit)


number = int(input("Enter a number to check if it's even or odd: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

import random
secret = random.randint(1, 1000)
guess = int(input("Guess a number between 1 and 1000: "))
while guess != secret:
    if guess < secret:
        print("Too low. Try again.")
    else:
        print("Too high. Try again.")
    guess = int(input("Your guess: "))  
    print("You guessed it!")
