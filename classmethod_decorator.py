# Creates a method that receives the class itself (not an instance) as its first argument. Useful when you want to create objects in different ways.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    @classmethod
    def from_birth_year(cls, name, birth_year):
        # cls refers to the Person class
        age = 2025 - birth_year
        return cls(name, age)  # Same as Person(name, age)
    
    def print_details(self):
        return self.name, self.age

# Two ways to create a Person
p1 = Person("Alice", 30)
p2 = Person.from_birth_year("Bob", 1990)  # Creates Bob, age 35


print(p1.print_details(), p2.print_details())
