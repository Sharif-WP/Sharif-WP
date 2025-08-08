#Ask the user to make a choice
#if the choice is not valid
#print an error message
#let the computer make a choice
#print the choice using emojis
#Determine the winner
#Ask the user if they want to continue
#if not 
#terminate the program
#DRY   -> Dont repeat yourself

import random
ROCK  = 'r'
PAPER = 'p'
SCISSOR = 's'

emojis = {'ROCK': '🥌', 'PAPER':'📃', 'SCISSOR' : '✂'}

choices = tuple(emojis.keys)

def get_user_choice():
    while True:
        user_choice= input('rock, paper, scissor ?(r/p/s)? ').lower()
        if user_choice in choices:
            return user_choice
        else:
            print ('Invalid choice!')

def display_choice(user_choice, computer_choice):
     print(f'You chose {emojis[user_choice]}')
     print (f'Computer chose {emojis[computer_choice]}')

def determine_winner(user_choice, computer_choice):
    if computer_choice == user_choice:
        print('Tie')
    elif (
        (user_choice == 'ROCK' and computer_choice == 'SCISSOR' ) or 
        (user_choice == 'PAPER' and computer_choice == 'ROCK') or
        (user_choice == 'SCISSOR'  and computer_choice == 'PAPER')):
        print('You win')
    else:
        print('You lose')
       
def play_game():
    while True:
        user_choice = get_user_choice()
        
        computer_choice = random.choice(choices)
    
        display_choice(user_choice, computer_choice)
        determine_winner(user_choice,computer_choice)
        
        should_continue = input('continue (y/n) ').lower()
        if should_continue == 'n':
            break
        
play_game()
        

            
            