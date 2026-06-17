answer = input("What is the capital of France? ")
answer = answer.lower()
while answer != "paris":
    print("Incorrect, try again.")
    answer = input("What is the capital of France? ")
    answer = answer.lower()

answer = input("What is 5 x 6? ")
while answer != "30":
    print("Incorrect, try again.")
    answer = input("What is 5 x 6? ")
    answer = answer.lower()