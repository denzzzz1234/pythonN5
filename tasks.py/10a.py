total_calories = 0
print ("how many calories have you eaten")
for counter in range(5):
    calories = int(input("Enter the number of calories: "))
    total_calories = total_calories + calories
print("The total number of calories eaten is:", total_calories)