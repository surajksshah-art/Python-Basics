# Parent class
class Animal:
    def __init__(self, species, age):
        self.species = species
        self.age = age

# Child class Dog
class Dog(Animal):
    def __init__(self, species, age, name):
        super().__init__(species, age)
        self.name = name

    def get_name(self):
        print("Dog name:", self.name)

    def make_sound(self):
        print(self.name, "says: Bark")

    def movement(self):
        print(self.name, "runs on land")

# Child class Fish
class Fish(Animal):
    def __init__(self, species, age, name):
        super().__init__(species, age)
        self.name = name

    def get_name(self):
        print("Fish name:", self.name)

    def make_sound(self):
        print(self.name, "says: Blub")

    def movement(self):
        print(self.name, "swims in water")

# Create 2 objects of Dog
dog1 = Dog("Mammal", 3, "Tommy")
dog2 = Dog("Mammal", 5, "Rocky")

# Create 2 objects of Fish
fish1 = Fish("Aquatic", 1, "Nemo")
fish2 = Fish("Aquatic", 2, "Dory")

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