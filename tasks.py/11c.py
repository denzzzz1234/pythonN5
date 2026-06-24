print("What year of high school are you in?")
year = int(input())

valid = False
while valid == False: 
    if year < 1 or year > 6:
        print("Year Invalid. ")
        print("Please enter a year between 1 and 6")
        year = int(input())
    else:
        valid = True
print("What is your name?")
name = input()