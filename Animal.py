class Animal:
    def __init__(self, species, age):
        self.species = species
        self.age = age

    def make_sound(self):
        print(f"The {self.species} makes a sound.")

    def movement(self):
        print(f"The {self.species} moves around.")


animal1 = Animal("Dog", 3)
animal2 = Animal("Bird", 1)

animal1.make_sound()
animal1.movement()

animal2.make_sound()
animal2.movement()