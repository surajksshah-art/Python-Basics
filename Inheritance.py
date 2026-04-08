# class Animal:
#     def __init__(self, species, age):
#         self.species = species
#         self.age = age

#     def make_sound(self):
#         print(f"The {self.species} makes a sound.")

#     def movement(self):
#         print(f"The {self.species} moves around.")


# animal1 = Animal("Dog", 3)
# animal2 = Animal("Bird", 1)

# animal1.make_sound()
# animal1.movement()

# animal2.make_sound()
# animal2.movement()

## Assiignment of OOP class:

# Parent classs
class Animal:
    species = ""
    age = 0

# Child class Dog
class Dog(Animal):
    name = ""

    def get_name(self):
        print("Dog name:", self.name)

    def make_sound(self):
        print(self.name, "says: Bark")

    def movement(self):
        print(self.name, "runs on land")

# Child class Fish
class Fish(Animal):
    name = ""

    def get_name(self):
        print("Fish name:", self.name)

    def make_sound(self):
        print(self.name, "says: Blub")

    def movement(self):
        print(self.name, "swims in water")

# Create 2 objects of Dog
dog1 = Dog()
dog1.name = "Tommy"
dog1.species = "Mammal"
dog1.age = 3

dog2 = Dog()
dog2.name = "Rocky"
dog2.species = "Mammal"
dog2.age = 5

# Create 2 objects of Fish
fish1 = Fish()
fish1.name = "Nemo"
fish1.species = "Aquatic"
fish1.age = 1

fish2 = Fish()
fish2.name = "Dory"
fish2.species = "Aquatic"
fish2.age = 2

# Call methods for Dog objects
dog1.get_name()
dog1.make_sound()
dog1.movement()

dog2.get_name()
dog2.make_sound()
dog2.movement()

# Call methods for Fish objects
fish1.get_name()
fish1.make_sound()
fish1.movement()

fish2.get_name()
fish2.make_sound()
fish2.movement()