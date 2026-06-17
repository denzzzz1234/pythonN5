# Quiz Program with Conditional Loops

# Question 1
attempts1 = 0

while True:
    answer = input("What is the capital of France? ")
    attempts1 += 1

    if answer.lower() == "paris":
        print("Correct!")
        print("Attempts:", attempts1)
        break
    else:
        print("Incorrect, try again.")

# Question 2
attempts2 = 0

while True:
    answer = input("What is 5 x 6? ")
    attempts2 += 1

    if answer == "30":
        print("Correct!")
        print("Attempts:", attempts2)
        break
    else:
        print("Incorrect, try again.")

# Question 3
attempts3 = 0

while True:
    answer = input("What planet do we live on? ")
    attempts3 += 1

    if answer.lower() == "earth":
        print("Correct!")
        print("Attempts:", attempts3)
        break
    else:
        print("Incorrect, try again.")

print("Well done! You completed the quiz.")