# Define a superhero class
class Superhero:
    def __init__(self, name, power):
        self.name = name
        self.power = power

    def speak(self):
        print(f"I am {self.name}, my power is {self.power}")

# Villain class inherits from Superhero
class Villain(Superhero):
    def __init__(self, name, power, weakness):
        super().__init__(name, power)
        self.__weakness = weakness

    def reveal(self):
        print(f"My weakness is {self.__weakness}")


# Create objects
hero = Superhero("Flash", "Speed")
villain = Villain("Reverse Flash", "Time Control", "Remorse")

# Call methods
hero.speak()
villain.speak()
villain.reveal()
