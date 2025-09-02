#collect the inputs from the user:principle, apr, year
#calculate the interest
#show the results to the user

def main():
    print("This is the monthly loan payment calculator!")
    print("")
    
    principle = float(input("Input the loan amount: "))
    apr = float(input("Input the annual interest rate: "))
    years = int(input("The amount of years: "))
    
    monthly_interest_rate = apr/ 1200
    amount_of_months = years *12
    monthly_payment = principle * monthly_interest_rate / (1-(1+ monthly_interest_rate)** (- amount_of_months))
    
    print("The monthly payment for this loan is: "+ str(monthly_payment))
main()