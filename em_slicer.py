#Ask the user to input the email
#Split the email using @, save the first name as the username, the second part as the domain
#Split the domain using ., so that we get the gmail & .com seperated

def main():
    print("Welcome to Email Slicer ")
    print("")
    
    email = input("Enter your email: ")
    
    (user_name, domain) = email.split("@")
    (domain, Extension) = domain.split(".")
    
    print("Username: ", user_name)
    print("Domain: ", domain)
    print("Extension: ", Extension)
while True:
    main()

    