"""
Object-Oriented Programming (OOP) is a programming paradigm that organizes software design around data, or objects, rather than functions and logic.
In OOP, objects are instances of classes, which can contain both data (attributes) and functions (methods) that operate on the data.
This approach allows for better modularity, code reusability, and easier maintenance.
"""

# Create an abstract animal class
# Extend the animal class to create a dog class and a cat class

class Animal:
    name: str
    species: str

    def __init__(self, name: str, species: str) -> None:
        self.name = name
        self.species = species

    def make_sound(self) -> str:
        pass

class Dog(Animal):
    def __init__(self, name: str, breed: str) -> None:
        super().__init__(name, species='Dog')
        self.breed = breed

    def make_sound(self) -> str:
        return "Woof!"

class Cat(Animal):
    breed = None
    __father = None  # Private attribute example
    # static variable example
    species_count = 0  # Static variable to keep track of the number of Cat instances

    def __init__(self, name, color, breed, father= None) -> None:
        super().__init__(name, species='Cat')
        self.color = color
        self.breed = breed
        self.__father = father

    def make_sound(self) -> str:
        return "Meow!" 
    
    def internal_method(self) -> str:
        return self.__private_method()  # Accessing the private method within the class
    
    def get_father(self) -> str:
        return self.__father  # Public method to access the private attribute

    # Private method example
    def __private_method(self) -> str:
        return "This is a private method."
    
# Create instances of Dog and Cat
dog = Dog(name="Buddy", breed="Golden Retriever")
cat = Cat(name="Whiskers", color="Tabby", breed="Siamese", father="Tom")

print(dog.make_sound())  # Output: "Woof!"
print(cat.make_sound())  # Output: "Meow!"
print(cat.internal_method())  # Accessing the private method through a public method
print(cat.get_father())  # Accessing the private attribute through a public method