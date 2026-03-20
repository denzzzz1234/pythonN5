print("What marks did you get on the math test?")
math = int(input())
print("What marks did you get on the  English test?")
english = int(input())
print("What marks did you get on the Computing test?")
computing = int(input())
total_score = math + english + computing
average = total_score / 3
print("Your average mark is:", average)