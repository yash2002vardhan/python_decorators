# Creates a function that lives inside a class but doesn't need access to the class or its instances. 
# It's basically a regular function that you've organized inside a class for convenience.

class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

# You can call it without creating an object
Calculator.add(5, 3)  # Returns 8

