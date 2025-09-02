#Generate the functions: add, subtract, multiply, divide, and modulus
#display user options
#ASk user to enter choice
#generate the choices
#Use while loop until the user wants to quit the game

def add(a,b):
    answer = a+b
    print(str(a) + "+" + str(b) + " = " + str(answer) + "\n" )

def sub(a,b):
    answer = a- b
    print(str(a) + " - " + str(b) + " = " + str(answer) + "\n")
     
def multiply(a,b):
    answer = a*b
    print(str(a) + " * " + str(b) + " = " + str(answer) + "\n")
    
def division(a,b):
    answer = a/b
    print(str(a) + " / " + str(b) + " = " + str(answer) + "\n")

def modulus(a,b):
    answer = a % b
    print(str(a) + " % " + str(b) + " = " + str(answer) + "\n")

while True:
    print("\n")
    print("A.Addition")
    print("B.Subtraction")
    print("C.Multiplication")
    print("D.Division")
    print("M.Modulus")
    print("E.Exit")

    choice = str(input("Enter your choice: ")).upper()

    if choice == 'A':
            print("Addition")
            a= int(input("Enter your first number: "))
            b= int(input("Enter your second number: "))
            add(a,b)
            
    elif choice == "B":
            print("Subtraction")
            a= int(input("Enter the first number: "))
            b= int(input("Enter the second number: "))
            sub(a,b)
            
    elif choice == "C":
            print("Multiplication")
            a= int(input("Enter the first number: "))
            b = int(input("Enter the second number: "))
            multiply(a,b)
            
    elif choice == "D":
            print("Division")
            a= int(input("Enter the first numbebr: "))
            b= int(input("Enter the second number: "))
            division(a,b)
            
    elif choice == "M":
            print("Modulus")
            a= int(input("Enter the first number: "))
            b= int(input("Enter the second number: "))
            modulus(a,b)
            
    elif choice == "E":
            print("Thank you for playing!")
            quit()
            

