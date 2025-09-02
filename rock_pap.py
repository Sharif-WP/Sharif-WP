#Ask the user to make a choice
#if the choice is not valid
#print an error message
#let the computer make a choice
#print the choice using emojis
#Determine the winner
#Ask the user if they want to continue
#if not 
#terminate the program

import random
choices = ('r', 'p', 's')
emojis = {'r': '🥌', 'p':'📃', 's': '✂'}

while True:
    user_choice= input('rock, paper, scissor ?(r/p/s)? ').lower()
    if user_choice not in choices:
        print ('Invalid choice!')
        continue
    
        
    computer_choice = random.choice(choices)
    print(f'You chose {emojis[user_choice]}')
    print (f'Computer chose {emojis[computer_choice]}')

    if computer_choice == user_choice:
        print('Tie')
    elif (
        (user_choice == 'r' and computer_choice == 's') or 
        (user_choice == 'p' and computer_choice == 'r') or
        (user_choice == 's' and computer_choice == 'p')):
        print('You win')
    else:
        print('You lose')
        
    should_continue = input('continue (y/n) ').lower()
    if should_continue != 'y':
        break
    

        