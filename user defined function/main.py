
from Graphics import rectangle
from Graphics import circle
from Graphics.Graphics_3D import cuboid
from Graphics.Graphics_3D import sphere

while True:
    print("\n1. Rectangle")
    print("2. Circle")
    print("3. Cuboid")
    print("4. Sphere")
    print("5. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        l = int(input("Enter length: "))
        b = int(input("Enter breadth: "))

        print("Area:", rectangle.area(l, b))
        print("Perimeter:", rectangle.perimeter(l, b))

    elif ch == 2:
        r = int(input("Enter radius: "))

        print("Area:", circle.area(r))
        print("Perimeter:", circle.perimeter(r))

    elif ch == 3:
        l = int(input("Enter length: "))
        b = int(input("Enter breadth: "))
        h = int(input("Enter height: "))

        print("Area:", cuboid.area(l, b, h))
        print("Perimeter:", cuboid.perimeter(l, b, h))

    elif ch == 4:
        r = int(input("Enter radius: "))

        print("Area:", sphere.area(r))
        print("Perimeter:", sphere.perimeter(r))

    elif ch == 5:
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")
