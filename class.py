# Create a Book class
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def describe(self):
        print(f"This book is '{self.title}' by {self.author}.")

# Create an object (instance) of the Book class
my_book = Book("The Python Guide", "Ada Lovelace")
my_book.describe()

#Let’s add a child class called EBook that inherits from Book:

class EBook(Book):
    def describe(self):
        print(f"'{self.title}' by {self.author} is available as an eBook.")
        
# Create an EBook object
digital_book = EBook("Learn Python Fast", "Grace Hopper")
digital_book.describe()

# Demonstrate polymorphism
class Animal:
    def move(self):
        print("This animal moves.")

class Dog(Animal):
    def move(self):
        print("Dog is running 🐕")

class Bird(Animal):
    def move(self):
        print("Bird is flying 🐦")

class Fish(Animal):
    def move(self):
        print("Fish is swimming 🐟")

# Try them out
dog = Dog()
bird = Bird()
fish = Fish()

dog.move()
bird.move()
fish.move()

