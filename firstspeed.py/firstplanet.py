print("Enter your mass (kg):")

try:
    mass = float(input())
except ValueError:
    print("Please enter a NUMBER for mass!")
    exit()

print("Enter the planet you want to go to:")
planet = input().lower()

gravity = {
    "mercury": 3.7,
    "venus": 8.87,
    "earth": 9.81,
    "mars": 3.71,
    "jupiter": 24.79,
    "saturn": 10.44,
    "uranus": 8.69,
    "neptune": 11.15
}

if planet in gravity:
    weight = mass * gravity[planet]
    print("Your weight on", planet, "is", round(weight, 2), "N")
else:
    print("Planet not recognised.")