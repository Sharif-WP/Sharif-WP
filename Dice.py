#Define ramdom
#use loop
    #Define function to ask the numnber of rolls
    #if statement to check the input
    #use an error checker
#use loop
    #Ask the user to roll the dice
    #if statement to check the input
    #use an errror checker
    #for loop and random method 
    
import random

def ask_rolls():
   while True:
       try:
          rolls = input('How many lines do you want to roll (1-3)? ')
          if 1 <= rolls <= 3 :
              return rolls
          else:
              print('Please enter a number between 1 and 3!')
        
       except ValueError:
           print('Invalid input. Please check your input')
        
while True:
    
        choice = input('Roll the Dice? (y/n) ')
        if choice == 'y':
            num_rolls = ask_rolls()
            print(f'You are playing ({num_rolls}) times')
            for i in range(num_rolls):
                die1 = random.randint(1,6)
                die2 = random.randint(1,6)
                print(f'Roll (i+1) :  ({die1}, {die2})')
        elif choice == 'n':
            print('Thanks for playing!')
            break
        else: 
            print('Invalid input')
        