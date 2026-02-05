# Lets you access a method like it's a variable. Instead of calling obj.get_something(), you can just use obj.something. 
# It makes your code cleaner and more intuitive.

class Circle:
    def __init__(self, radius):
        self.radius = radius
    
    @property
    def area(self):
        return 3.14159 * self.radius * self.radius

c = Circle(5)
print(c.area)  # Notice: no parentheses! Prints 78.54
# Feels like accessing a variable, but it's calculated
