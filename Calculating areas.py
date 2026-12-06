import math


def areas():
    while True:
        choice = input(
            "If you want to find area of rectangle type '1', square type '2', "
            "triangle type '3', circle type '4' or type 'exit' to leave: "
        ).strip()

        if choice.lower() == "exit":
            print("Exiting calculator. See you!")
            break

        if choice == "1":
            try:
                length = float(input("Type the Length of the Rectangle: "))
                breadth = float(input("Type the Breadth of the Rectangle: "))
            except ValueError:
                print("Please enter numeric values.")
                continue
            print(f"Area of the rectangle is = {length * breadth}\n")

        elif choice == "2":
            try:
                length = float(input("Type the Side Length of the Square: "))
            except ValueError:
                print("Please enter a numeric value.")
                continue
            print(f"Area of the Square is = {length * length}\n")

        elif choice == "3":
            try:
                base = float(input("Enter the Base of the Triangle: "))
                height = float(input("Enter the Height of the Triangle: "))
            except ValueError:
                print("Please enter numeric values.")
                continue
            result = 0.5 * base * height
            print(f"Area of the Triangle = {result}\n")

        elif choice == "4":
            try:
                radius = float(input("Enter the radius of the circle: "))
            except ValueError:
                print("Please enter a numeric value.")
                continue
            area = math.pi * (radius ** 2)
            print(f"Area of the Circle = {round(area, 2)}")

        else:
            print("Invalid choice! Please type 1, 2, 3, 4, or 'exit'.\n")


if __name__ == "__main__":
    areas()
