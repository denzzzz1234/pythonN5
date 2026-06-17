counter bottle_count = 0
bottle_count = int(input("99 bottles of beer on the wall take one down pass it around *  * "))
while bottle_count > 0:
    print(f"{bottle_count} bottles of beer on the wall, {bottle_count} bottles of beer. Take one down and pass it around, {bottle_count - 1} bottles of beer on the wall.")
    bottle_count -= 1