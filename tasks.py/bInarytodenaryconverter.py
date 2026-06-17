print("What is your decimal number?")
decimal_number = int(input())
binary_number = ""
while decimal_number > 0:
    remainder = decimal_number % 2
    binary_number = str(remainder) + binary_number
    decimal_number = decimal_number // 2
print("The binary representation is:", binary_number)