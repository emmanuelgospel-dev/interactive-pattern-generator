# -----------------------------
# Shape Generator System
# -----------------------------

def left_triangle(n):
    for i in range(1, n + 1):
        print("*" * i)


def right_triangle(n):
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * i)


def inverted_left_triangle(n):
    for i in range(n, 0, -1):
        print("*" * i)


def inverted_right_triangle(n):
    for i in range(n, 0, -1):
        print(" " * (n - i) + "*" * i)


def pyramid(n):
    for i in range(n):
        print(" " * (n - i - 1) + "*" * (2 * i + 1))


def inverted_pyramid(n):
    for i in range(n, 0, -1):
        print(" " * (n - i) + "*" * (2 * i - 1))


def double_pyramid(n):
    for i in range(n):
        space = " " * (n - i - 1)
        stars = "*" * (2 * i + 1)
        print(space + stars + space + stars)


def inverted_double_pyramid(n):
    for i in range(n, 0, -1):
        space = " " * (n - i)
        stars = "*" * (2 * i - 1)
        print(space + stars + space + stars)


def hourglass(n):
    inverted_pyramid(n)
    pyramid(n)


# -----------------------------
# Pascal Triangle
# -----------------------------
def pascal_left(n):
    for i in range(n):
        val = 1
        for j in range(i + 1):
            print(val, end=" ")
            val = val * (i - j) // (j + 1)
        print()


def pascal_right(n):
    for i in range(n):
        print(" " * (n - i), end="")
        val = 1
        for j in range(i + 1):
            print(val, end=" ")
            val = val * (i - j) // (j + 1)
        print()


# -----------------------------
# Menu System
# -----------------------------
def main():
    name = input("Enter your name: ")
    print(f"\nWelcome, {name}!\n")

    menu = {
        "1": ("Left Triangle", left_triangle),
        "2": ("Right Triangle", right_triangle),
        "3": ("Inverted Left Triangle", inverted_left_triangle),
        "4": ("Inverted Right Triangle", inverted_right_triangle),
        "5": ("Pascal Left Triangle", pascal_left),
        "6": ("Pascal Right Triangle", pascal_right),
        "7": ("Diamond (Hourglass)", hourglass),
        "8": ("Pyramid", pyramid),
        "9": ("Double Pyramid", double_pyramid),
        "10": ("Inverted Pyramid", inverted_pyramid),
        "11": ("Inverted Double Pyramid", inverted_double_pyramid),
        "12": ("Hour Glass", hourglass)
    }

    print("Select a shape:")
    for k, v in menu.items():
        print(k, "-", v[0])

    choice = input("\nEnter option: ")
    rows = int(input("Enter number of rows: "))

    if choice in menu:
        print()
        menu[choice][1](rows)
    else:
        print("Invalid option")


if __name__ == "__main__":
    main()