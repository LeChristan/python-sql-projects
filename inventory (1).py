import os

script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)



#========The beginning of the class==========
class Shoe:
# Initialise the following attributes
    def __init__(self, country, code, product, cost, quantity):
        self.country = country
        self.code = code
        self.product = product
        self.cost = cost
        self.quantity = quantity

    # Function to get the cost of shoes
    def get_cost(self):

        return self.cost

    # Function to get the quantity of the shoes
    def get_quantity(self):

        return self.quantity

    # String method to output class in user friendly way
    def __str__(self):

        return (f"Product: {self.product}\n"
                f"Cost: R{self.cost}\n"
                f"Quantity: {self.quantity}\n"
                f"Country: {self.country}\n"
                f"Code: {self.code}")


#=============Shoe list===========
'''
The list will be used to store a list of objects of shoes.
'''
shoe_list = []


#==========Functions outside the class==============
def read_shoes_data():

    """This function opens the inventory file, reads through all the
    lines in the file. Then create objects of each line according to
    the Shoe class. Then finally all the objects gets added to the
    shoe_list to get easy access to all the shoe objects.
    """

    # Open text inventory text file
    try:
        with open("inventory.txt", "r") as file:
            # Read first line of text
            skip_first_line = file.readline()
            # Read rest of text file
            all_line_txt = file.readlines()
            #Loop through all lines of text
            for line in all_line_txt:
                # Each line should be split into a list with its own items
                line = line.strip().split(",")
                # Assign each index of list of text line to appropriate class attribute
                one_shoe = Shoe(line[0], line[1], line[2], line[3], line[4])
                shoe_list.append(one_shoe)
        print("File has been read. ")
    except FileNotFoundError:
        print("File not found. Make sure the inventory text file is in " \
        "the same folder as your program.")


def capture_shoes():

    """This function allows the user to create a new shoe object that
    also gets added to the already existing shoe_list where all the
    other shoe objects are stored
    """

    # Ask user to enter shoe attributes
    new_shoe_country = input("Enter country: ")
    new_shoe_code = input("Enter code: ")
    new_shoe_product = input("Enter product: ")
    new_shoe_cost = input("Enter cost: ")
    new_shoe_quantity = input("Enter quantity: ")

    # Create new shoe object
    new_shoe = Shoe(new_shoe_country, new_shoe_code, new_shoe_product,
                    new_shoe_cost, new_shoe_quantity)
    # Add new shoe object to shoe list
    shoe_list.append(new_shoe)
    # Write new shoe to file
    with open("inventory.txt", "a") as file:
        file.write("\n")
        file.write(
            f"{new_shoe_country},{new_shoe_code},{new_shoe_product},"
            f"{new_shoe_cost},{new_shoe_quantity}"
        )



def view_all():

    """This function lets the user print out and view all the shoe
    objects stored in the shoe_list list.
    """

    # Loop through shoe list
    if len(shoe_list) == 0:
        print()
        print("Use option 7 first to read from the text file...")
        print()
    else:
        for shoe in shoe_list:
            print(shoe)
            print()



def re_stock():

    """This function searches for the shoe object with the lowest stock
    value in the shoe_list. After the object has been found, the user
    gets the option to add more stock to the shoe object with the lowest
    stock value. That value gets also updated to the text file.
    """

    # Create a empty list to store all the quantity values
    quantity_list = []
    # Loop through the shoe list to find lowest quantity
    for shoe in shoe_list:
        shoe.quantity = int(shoe.quantity)
        quantity_list.append(shoe.quantity)
    # Find the lowest value in quantity list
    try:
        lowest_quantity = min(quantity_list)
        # Find the index of the lowest value
        index_of_lowest = quantity_list.index(lowest_quantity)
        # Find the shoe with the lowest value
        lowest_quantity_shoe = shoe_list[index_of_lowest]
        print("The shoe with the lowest stock value: ")
        print(lowest_quantity_shoe)
        print()
        add_or_not = input("Would you like to add stock?\nEnter yes or" \
        " no: ")
        if add_or_not.lower() == "yes":
            new_shoe_list = []
            add_amount = int(input("How much would you like to add? "))
            new_quantity = lowest_quantity + add_amount
            print(f"New quantity: {new_quantity}")
            print()
            for shoe in shoe_list:
                new_shoe_list.append(shoe)
            # Find the lowest shoe and change the value to new value
            new_shoe_list[index_of_lowest].quantity = new_quantity
            print(new_shoe_list[index_of_lowest])
            # Open the text file and update the changes made to the shoe
            # quantity
            with open("inventory.txt", "w") as file:
                file.write("Country,Code,Product,Cost,Quantity")
                file.write("\n")
                for shoe in new_shoe_list:
                    line_to_write = f"{shoe.country},{shoe.code},{shoe.product},{shoe.cost},{shoe.quantity}\n"
                    file.write(line_to_write)


    except ValueError:
        print("Select option 7 first to read shoe data and then try " \
        "again...")
        print()

def search_shoe():

    """This function lets the user search for a shoe in the shoe_list
    by entering the code of that particular shoe. The shoe with the
    matching code will be found and be presented to the user
    """

    shoe_codes = []
    # Ask user for shoe code
    user_code = input("Enter shoe code: ")
    # Add all the codes from the shoe_list to the shoe_codes list
    for code in shoe_list:
        shoe_codes.append(code.code)
    # Loop through the list of codes in shoe_codes
    for match in shoe_codes:
        # Check if the code that the user entered matches the code from the
        # shoes_code list
        if user_code == match:
            # Find the index of the code in shoe_codes
            index_of_code = shoe_codes.index(match)
            # Print the shoe based on the input of the user using the index of
            # the code in shoe_codes
            print(shoe_list[index_of_code])
            print()


def value_per_item():

    """This function takes the quantity of each shoe object and multiplies
    it with the cost of that shoe object to determine the total value of
    that shoe
    """

    # Loop through all the objects in shoe_list
    for shoe in shoe_list:
        value_of_shoe = int(shoe.cost) * int(shoe.quantity)
        print(f"Value of {shoe.product}, code: {shoe.code} is R{value_of_shoe}")
        print()


    # This function will calculate the total value for each item.
    # Please keep the formula for value in mind: value = cost * quantity.
    # Print this information on the console for all the shoes.


def highest_qty():

    """This function searches for the shoe object with the highest quantity
    value and then shows that, that shoe object is for sale.
    """

    # Empty list to store all quantities
    shoe_quantities = []
    # Loop through list of objects
    for shoe in shoe_list:
        shoe_quantities.append(int(shoe.quantity))
    # Find the higest value in list
    higest_value = max(shoe_quantities)
    # Find index of higest value
    index_of_higest = shoe_quantities.index(higest_value)
    # Print shoe with the higest quantity
    print("This shoe is for sale!")
    print(shoe_list[index_of_higest])



# #==========Main Menu=============
# '''
# Create a menu that executes each function above.
# This menu should be inside the while loop. Be creative!
# '''
print("Hi! This program stores all the shoe data in the warehouse.\n" \
"There is a range of functions you can do...\n\nYou can:")
print()



# If conditional to determine which function should be used
while True:
    print("1. Read or update shoe data from the text file\n" \
    "2. View all the shoes in the warehouse\n" \
    "3. Find the shoe with the lowest quantity and restock it\n" \
    "4. Search for any shoe by the shoe's code\n" \
    "5. Calculate the value for each shoe\n" \
    "6. Find the shoe with the highest quantity and mark as for sale\n" \
    "7. Capture shoe data\n" \
    "8. Exit the program")
    print()
    user_choice = input("Enter your choice by referring to the number of " \
"your desired action: ")
    if user_choice == "1":
        read_shoes_data()
    elif user_choice == "2":
        view_all()
    elif user_choice == "3":
        re_stock()
    elif user_choice == "4":
        search_shoe()
    elif user_choice == "5":
        value_per_item()
    elif user_choice == "6":
        highest_qty()
    elif user_choice == "7":
        capture_shoes()
    elif user_choice == "8":
        print("Goodbye!")
        break
    else:
        print("Oops, seems you entered the wrong input. Only refer to" \
        " the number of the function...")


# End of code











