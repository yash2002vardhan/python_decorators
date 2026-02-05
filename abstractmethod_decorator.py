# Marks a method that must be implemented by any child class. It's like a contract that says "if you inherit from me, you must define this method."


from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass  # No implementation here

class Dog(Animal):
    def speak(self):
        return "Woof!"

# this will cause an error, as the speak method has not been implemented
class Cat(Animal):

    def chirp(self):
        return "Sing"

# This would cause an error:
animal = Animal()  # Can't create abstract class

# This works:
dog = Dog()
print(dog.speak())  # "Woof!"
