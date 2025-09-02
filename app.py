import random

class Dice:
    def roll(self):
        first = random.randint(1,6)
        second = random.randint(1,6)
        return first, second
    
    
dice = Dice()
print(dice.roll())

members = ['Sharif', 'Travor', 'Gorretti', 'Amon', 'Bright']

def person():
        person1= random.randint(0,4)
        return members[person1]

print(person())