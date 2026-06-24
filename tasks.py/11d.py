print ("What is your name?")
name = input()

print("What is your gender?")
gender = input()
if gender == "male" or gender == "female":
    valid = True
else:
    print("Invalid gender. Please enter 'male' or 'female'.")
    gender = input()

print("What is your age?")
age = int(input())
if age < 1 or age > 120:
    print("Invalid age. Please enter an age between 1 and 120.")
    age = int(input())