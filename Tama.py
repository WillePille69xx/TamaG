import random

class Tama:
    def __init__(self, name):
        self.name = name
        self.hunger = 50
        self.health = 100
        self.happiness = 50
        self.age = 0
        self.tiredness = 0
        self.dirtiness = 0
        self.life_span = 0
        self.is_sick = False
        self.is_alive = True
        self.is_depressed = False
        self.accident_chance = 0
    
    def birth(self):
        print(f"{self.name} has been born! Welcome to the world!")
        self.life_span = random.randint(5, 15)
        self.status()

    def feed(self, food):
        if not self.is_alive:
            print(f"{self.name} is no longer with us.")
            return
        if self.tiredness <= 3:
            self.tiredness += 1
            self.hunger -= food
            if self.hunger < 0:
                self.hunger = 0
            print(f"{self.name} has been fed. Hunger level: {self.hunger}")
        else:
            print(f"{self.name} is too tired to eat.")
        
    def play(self):
        if not self.is_alive:
            print(f"{self.name} is no longer with us.")
            return
        if self.tiredness <= 3:
            self.tiredness += 1
            self.accident_chance = random.randint(1, 100)
            if self.accident_chance <= 5:
                self.happiness += 10
                self.hunger += 10
                self.dirtiness += 5
                if self.happiness > 100:
                    self.happiness = 100
                    print(f"{self.name} is overjoyed! Happiness level: {self.happiness}")
                else:
                    print(f"{self.name} is playing. happiness level: {self.happiness}")
            else:
                self.happiness -= 10
                self.hunger += 5
                self.dirtiness += 10
                self.health -= 5
                print(f"{self.name} had an accident while playing! happiness level: {self.happiness}, health level: {self.health}")
        else:
            print(f"{self.name} is too tired to play. ")
    
    def clean(self):
        if not self.is_alive:
            print(f"{self.name} is no longer with us.")
            return
        if self.tiredness <= 3:
            self.tiredness += 1
            self.dirtiness = 0
            print(f"{self.name} has been cleaned. Dirtiness level: {self.dirtiness}")
        else:
            print(f"{self.name} is too tired to be cleaned.")

    def check_health(self):
        if self.hunger > 80:
            self.health -= 10
            print(f"{self.name} is very hungry! Health level decreased to: {self.health}")
        if self.dirtiness > 50:
            self.is_sick = True
            self.health -= 20
            print(f"{self.name} is sick due to dirtiness! Health level decreased to: {self.health}")
        if self.is_depressed:
            self.health -= 15
            print(f"{self.name} is depressed and harmed themself! Health level decreased to: {self.health}")
        if self.health <= 0:
            self.is_alive = False
            print(f"{self.name} has passed away.")    
    
    def age_up(self):
        if not self.is_alive:
            print(f"{self.name} is no longer with us.")
            return
        self.age += 1
        self.tiredness = 0
        self.check_health()
        print(f"{self.name} has aged up! Current age: {self.age}")

    def kill(self):
        if not self.is_alive:
            print(f"{self.name} is no longer with us.")
            return
        self.is_alive = False
        print(f"{self.name} has been killed. Rest in peace.")
    
    def status(self):
        if not self.is_alive:
            print(f"{self.name} is no longer with us.")
            return
        print(f"Name: {self.name}")
        print(f"Hunger: {self.hunger}")
        print(f"Health: {self.health}")
        print(f"Happiness: {self.happiness}")
        print(f"Age: {self.age}")
        print(f"Expected Life Span: {self.life_span}")
        print(f"Tiredness: {self.tiredness}")
        print(f"Dirtiness: {self.dirtiness}")
        print(f"Sick: {'Yes' if self.is_sick else 'No'}")
    

    
