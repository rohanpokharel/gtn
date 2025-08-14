class Person:
    def greetAll(self):
        print("Good afternoon, this is python class")
    def sayHello(self):
        print("Hello World!")
class calculator:
    def add(self, a, b):
        return a + b
    def multiply(self, a , b):
        return a * b
calc = calculator()
print(calc.add(10,20))
class Circle:
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius * self.radius
s = Circle(5)
print(s.area())
class Animal:
    def speap(self):
     print("Animal speaks.")
class Animal(Cat):
    def meow(self):
        print("Meow meow")
c = Animal()