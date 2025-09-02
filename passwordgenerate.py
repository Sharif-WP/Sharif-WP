#Ask the user if they want to generate a password
#if yes, ask for the password length
#Generate the password
#print the password
#if initial response is no, exit the program
import string
import random

characters = list(string.ascii_letters + string.digits + "@#%^&*()")

def generate_password():
    try:
        
     password_length = int(input("How long would you like your password to be? "))
    except ValueError:
     print("Please enter a valid number!")
     return
    
    random.shuffle(characters)
    password = []
    
    for x in range (password_length):
        password.append(random.choice(characters))
    random.shuffle(password)
    
    password = "".join(password)
    print(password)
    
option = input("Do you want to generate a password? (Yes/No)")

if option == 'yes':
    generate_password()
elif option == 'no':
    print("Program Ended")
    quit()
else:
    print("Ivalid input, please enter yes or no")

    
    