#def function that slices schools depending on the level
#Ask the user for the schools attended
#split the schools using  high/ secondary, primary, university/college
#print Exit when tired of playing the game

def main():
    print("Welcome to School's slicer")
    print("")
    
    school = str(input("Enter the school: "))
    print("")
    (primary,secondary) = school.split("primary")
    
    schhol2 = str(input("Enter the "))
    print("")
    choice = str(input("Enter school choice: (p/s/h/s/u): ")).lower()
    
    if choice == 'p':
        input("Enter primary school: ")
    elif choice == 's' or choice == 'h':
        input("En")
while True:
    main()