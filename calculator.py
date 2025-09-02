#Define the functions: add,multuply, div, sabtruct
#Display options to the user
#ask for values
#call the functions 
#while loop to continue the program until the user wants to quit

def add(a,b):
    answer = a+b
    print(str(a) + " + " + str(b) + " = " + str(answer) + "\n")
    
def sub(a,b):
    answer = a-b
    print(str(a) + "+ " + str(b) + " = " + str(answer) + "\n")
    
def multiply(a,b):
    answer = a* b
    print(str(a) + " + " + str(b) + " = " + str(answer) + "\n")
    
def div(a,b):
    answer = a/b
    print(str(a) + " + " + str(b) + " = " + str(answer) + "\n")
    
def modulus(a,b):
    answer  = a%b
    print(str(a) + " + " + str(b) + " = " + str(answer) + "\n")
  
while True:  
    print('A.Addition')
    print('B.Subtractiton')
    print('C.MUltiplication')
    print('D.Division')
    print('M.Modulus')
    print('E.Exit')

    choice = input("Enter your choice: ").upper()

    if choice == 'A':
        print("Addition")
        a = int(input('Enter the first number: '))
        b= int(input('Enter the second number: '))
        add(a,b)

    elif choice == 'B':
        print('Subtraction')
        a= int(input('Enter the first number: '))
        b = int(input('Enter the second number: '))
        sub(a,b)
        
    elif choice == 'C':
        print('multiplication')
        a= int(input('Enter the first number: '))
        b= int(input('Enter the secoond number: '))
        multiply(a,b)
        
    elif choice == 'D':
        print('Division')
        a= int(input('Enter the first number: '))
        b= int(input('Enter the second number '))
        div(a,b)

    elif choice == 'M':
        print('Modulus')
        a= int(input('Enter the first number: '))
        b= int(input('Enter the second number: '))
        modulus(a,b)
        
    elif choice == 'E':
        print('Thank you for playing!')
        quit()
