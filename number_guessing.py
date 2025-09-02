#Generate a random number

#Loop
#Ask the user to make a guess
#if not a valid number
#print an error
#if number < guess 
#print number too low
#if  number > guess
#print number too high
#else
#print well done

import random

number_to_guess = random.randint(1, 100)

while True:
    try:
        guess = int(input('Make a guess (1-100) '))

        if guess < number_to_guess:
         print('The number is too low')
        elif guess > number_to_guess:
         print('The number is too high')
        else:
         print('Well done')
         break
    except ValueError:
        print('Please Enter a valid number')