
if age >= 18:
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
age = int(age_text)
print(f"Next year you will be {age + 1}")
