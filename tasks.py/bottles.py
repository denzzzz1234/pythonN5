def bottle_text(n: int) -> str:
    return ("no more bottles" if n == 0 else
            "1 bottle" if n == 1 else
            f"{n} bottles")


def verse(n: int) -> str:
    first = f"{bottle_text(n).capitalize()} of beer on the wall, {bottle_text(n)} of beer.\n"
    if n == 0:
        second = "Go to the store and buy some more, 99 bottles of beer on the wall.\n"
    else:
        take = "no more bottles" if n - 1 == 0 else ("1 bottle" if n - 1 == 1 else f"{n-1} bottles")
        second = f"Take one down, pass it around, {take} of beer on the wall.\n"
    return first + second


if __name__ == '__main__':
    for counter in range(99, -1, -1):
        print(verse(counter))