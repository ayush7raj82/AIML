#Q-1: Rectangle Class
#Write a Rectangle class in Python language, allowing you to build a rectangle with length and width attributes.

#Create a Perimeter() method to calculate the perimeter of the rectangle and a Area() method to calculate the area of ​​the rectangle.

#Create a method display() that display the length, width, perimeter and area of an object created using an instantiation on rectangle class.

class Rectangle:
    def __init__(self):
        self.length = 0
        self.breadth = 0
        self.menu()

    def menu(self):
        user_input = input("""
What do you want to find?
1. Area
2. Perimeter
3. Exit
""")

        if user_input == '2':
            self.perimeter()
        elif user_input == '1':
            self.area()
        else:
            return

    def perimeter(self):
        self.length = float(input("Enter length: "))
        self.breadth = float(input("Enter breadth: "))
        result = 2 * (self.length + self.breadth)
        print("Perimeter =", result)
        self.menu()

    def area(self):
        self.length = float(input("Enter length: "))
        self.breadth = float(input("Enter breadth: "))
        result = self.length * self.breadth
        print("Area =", result)
        self.menu()


obj1 = Rectangle()