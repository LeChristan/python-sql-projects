import math 
# program for two financial calculators
# print two options for calculator
print("Investment - to calculate the amount of interest you'll earn on your investment.")
print("Bond - to calculate the amount you'll have to pay on a home loan.")
print()
# declare variable to choose between investment and bond
invest_or_bond = input("Enter either “investment” or “bond” from the menu above " \
"to proceed: ")
# use if statement to determine which calculator will be used
# investment calculation under first if
if invest_or_bond == "INVESTMENT" or invest_or_bond == "investment" :
    deposit_amount = int(input("Enter amount here "))
    interest_rate = float(input("Enter the interest rate: "))/100
    years = int(input("For how many years do you want to invest? "))
    interest = input("Simple or compound interest? ")
    if interest == "SIMPLE" or interest == "simple" :
        simple_total = deposit_amount*(1+interest_rate*years)
        print(f"R{simple_total}")
    elif interest == "COMPOUND" or interest == "compound" :
        compound_total = deposit_amount*math.pow((1+interest_rate),years) 
        print(round(compound_total,2))
    else : 
        print("Error. Try to enter your choice in all capitals or no capitals.")
# if not investment then bond calculator will be used
elif invest_or_bond == "bond" or invest_or_bond == "BOND" :
    house_value = int(input("Enter the value of the house: "))
    house_interest = float(input("Enter the interest rate here: "))/100
    monthly_interest = house_interest/12
    months_repay = int(input("Enter the amount of months you would like to repay the bond: "))
    bond_repay = (monthly_interest*house_value)/(1-(1+monthly_interest)**(-months_repay))
    print()
    print(f"The monthly payments will work out to a total of R{round(bond_repay,2)} per month")
# if not investment or bond then print error
else:
    print("Error. Enter your answer in uppercase or lowercase.")
# end of code



