#computer guesssing game

def computer_guessses():
    """The computer uses the binary algorithm to give feedback after each guess"""
    low = 1
    high = 100
    guesses = 0
    feedback = ''
    print("Welcome to the computer guessing game")
    print("Think of a secret number from 0 - 100")
    print("I will try to guess the number and you give me feedback after each guess")
    print("'h' for number too high")
    print("'l' for number too low")
    print("'c' for number is correct")

    while feedback != 'c':
        guess = (low + high) // 2
        guesses += 1
        feedback = input(f"My guess #{guesses} is {guess}. Am I (h)igh, (l)ow, or (c)orrect: ").lower()
        if feedback == 'h':
            high = guess - 1
        elif feedback == 'l':
            low = guess + 1
        elif feedback != 'c':
            print("Oops, I don't understand. Please enter 'h', 'l', or 'c'.")

    print(f"\nI guessed your number {guess} in {guesses} tries!")
    print("Binary search is very powerful!")

computer_guessses()
