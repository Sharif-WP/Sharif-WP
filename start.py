sum1 = input("Enter first  number: ")
sum2 =  input("Enter second number:")
result = int(sum1 ) + int(sum2)

print("The sum is:", result)

import random 
class Dice:
    def roll(self):
       first =  random.randint(1,6)
       second =  random.randint(1,6)
       return first, second


dice = Dice ()
print(dice.roll())