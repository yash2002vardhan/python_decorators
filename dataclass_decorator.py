# Automatically writes boilerplate code for you. Instead of writing __init__, __repr__, and comparison methods yourself, 
# Python generates them based on the variables you define.

from dataclasses import dataclass

@dataclass
class Book:
    title: str
    author: str
    pages: int
    price: float = 9.99  # Default value

# Python automatically creates __init__ for you
book = Book("1984", "George Orwell", 328)
print(book)
# Book(title='1984', author='George Orwell', pages=328, price=9.99)

# Comparison works automatically
book2 = Book("1984", "George Orwell", 328)
print(book == book2)  # True
