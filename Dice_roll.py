#Ask user to roll the dice
#Ask the user the number of lines
#Define the class Dice
#Use the while loop
#use the random method

import random

def ask_rolls():
    while True:
        try:
            rolls = int(input('How many times do you want to roll the dice (1-3)? '))
            if 1 <= rolls <= 3:
                return rolls
            else:
                print('Please enter a number between 1 and 3.')
        except ValueError:
            print('Invalid input. Please enter a number')

while True:
    choice = input('Roll the Dice (y/n)? ')
    if choice == 'y':
        num_rolls = ask_rolls()
        print(f'Rolling the dice {num_rolls} times:')
        for i in range(num_rolls):
            die1 = random.randint(1,6)
            die2 = random.randint(1,6)
            print(f'Roll {i+1}: ({die1}, {die2})')
    elif choice == 'n':
        print('Thanks for playing!')
        break
    else:
        print('Invalid input')

