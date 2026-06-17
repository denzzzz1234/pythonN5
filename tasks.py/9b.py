number = 45
guess = int(input("Guess the number: "))

while guess != number:
    if number > guess:
        print("Too low.")
    elif number < guess:
        print("Too high.")
    guess = int(input("Guess the number: "))
print("well done you guessed the number")
print("Congratulations! You guessed the number.")