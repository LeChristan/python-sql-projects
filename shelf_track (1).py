''' This program is used to store and manipulate data for a book store.
    The program will make use of a database to store, edit and update
    the books stored in the database. The user should be able to do a
    range of functions with the database via the menu option.
'''
import sqlite3
# Create the database for the book store
bookstore_database = sqlite3.connect('ebookstore.db')
# Get the cursor object in order to execute commands
cursor = bookstore_database.cursor()

# Create the book table
cursor.execute('''
               CREATE TABLE IF NOT EXISTS book (
               id INTEGER PRIMARY KEY,
               title TEXT,
               authorID INTEGER,
               qty INTEGER)
               ''')

bookstore_database.commit()

# Insert the values into the book table
book_data = [(3001, 'A Tale of Two Cities', 1290, 30),
             (3002, 'Harry Potter and the Philosophers Stone', 8937, 40),
             (3003, 'The Lion, the Witch and the Wardrobe', 2356, 25),
             (3004, 'The Lord of the Rings', 6380, 37),
             (3005, 'Alice’s Adventures in Wonderland', 5620, 12)]
# Batch insert
cursor.executemany("INSERT OR IGNORE INTO book (id, title, authorID, qty) " \
"VALUES (? , ?, ?, ?)", book_data)
# Save changes to table
bookstore_database.commit()


# Create function that adds a book to the table
def add_book():
    try:
        user_title = input("Please enter the title of the book: ")
        while True:
            user_authorid = int(input("Please enter an authorID: "))
            if user_authorid >= 1000 and user_authorid <= 9999:
                user_qty = int(
                    input("How many of these books are here? "))
                # Uses a placeholders to prevent SQL injection
                add_field = "INSERT INTO book VALUES (?, ?, ?, ?)"
                # Find the last ID of table
                cursor.execute("SELECT Max(id) FROM book")
                # Fetch the last value from id to create new id
                last_value = cursor.fetchone()[0]
                new_id = last_value + 1
                # Pass the data as a second argument and execute to add new field
                cursor.execute("SELECT * FROM author WHERE id = ?", (user_authorid,))
                record_exist = cursor.fetchone()
                if record_exist:
                    cursor.execute(
                        add_field, (new_id, user_title, user_authorid, user_qty))
                    # Commit the added book
                    bookstore_database.commit()
                    print("Book added!")
                else:
                    author_name = input("Please enter the author name: ")
                    author_ctry = input("Enter author country: ")
                    cursor.execute(
                        add_field, (new_id, user_title, user_authorid, user_qty)
                    )
                    add_to_author = "INSERT INTO author VALUES (?, ?, ?)"
                    cursor.execute(
                        add_to_author, (user_authorid, author_name, author_ctry)
                    )
                    # Save changes
                    bookstore_database.commit()
                    print("Book has been added as well as the new author!")
                break
            else:
                print("Oops, wrong input. Only enter 4 digits...")
                print()

    except sqlite3.IntegrityError:
        print("Please enter a unique ID...")
    except ValueError:
        print("Please enter the appropriate input for the appropriate"
                " field...")


# Create a function that updates information of a book
def update_book():
    update_id = input("Which ID would you like to change? Input the ID here: ")
    # Check if id exists in the table
    cursor.execute("SELECT 1 FROM book WHERE id = ? LIMIT 1", (update_id,))
    result = cursor.fetchone()
    if result:
        # Find the attribute which the user wants to change
        change_what = int(input("What attribute would you like to change?\n"
                                "Enter 1 to edit the title.\nEnter 2 to edit the " \
                                "authorID\nEnter 3 to "
                                "edit the quantity.\nEnter your choice here: "))
        if change_what == 1:
            value_of_column = input("Enter the value you want to update: ")
            # Define the query of the user to the database
            sql_query = "UPDATE book SET title = ? WHERE id = ?"
            input_data = (value_of_column, update_id)
            cursor.execute(sql_query, input_data)
            # Save changes
            bookstore_database.commit()
            print("Field has been updated!")
        elif change_what == 2:
            value_of_column = input("Enter the value you want to update: ")
            # Define the query of the user to the database
            sql_query = "UPDATE book SET authorID = ? WHERE id = ?"
            input_data = (value_of_column, update_id)
            cursor.execute(sql_query, input_data)
            # Save changes
            bookstore_database.commit()
            print("Field has been updated!")
        elif change_what == 3:
            value_of_column = input("Enter the value you want to update: ")
            # Define the query of the user to the database
            sql_query = "UPDATE book SET qty = ? WHERE id = ?"
            input_data = (value_of_column, update_id)
            cursor.execute(sql_query, input_data)
            # Check whether changes has been made
            rows_updated = cursor.rowcount
            if rows_updated > 0:
                bookstore_database.commit()
                print()
                print("Record has been updated!")
            else:
                print()
                print("Record did not exist therefore cannot be updated...")
    else:
        print()
        print("The ID you have entered does not exist")


# Create a function that lets the user delete a book from the table
def delete_book():
    delete_by_id = int(input("Enter the id of the book you want to delete: "))
    # Define the query of the user to the database
    delete_record = "DELETE FROM book WHERE id = ?"
    # If statement to check if record exists
    if len(delete_record) == 0:
        print("Book does not exist...")
    else:
        # Pass the second argument and execute the deletion of the record
        cursor.execute(delete_record, (delete_by_id,))
        # Save changes
        bookstore_database.commit()
        print("Book has been deleted...")


# Create a function that lets the user search for a book
def search_book():
    column_names = ["id", "title", "authorID", "qty"]
    while True:
        column_attribute = input("You can search the record by: \nid\ntitle"
        "\nauthorID\nqty\nChoose your option by entering one of the above"
        " options: ")
        if column_attribute in column_names:
            value_of_searched = input(f"Enter value of {column_attribute}: ")
            # Use placeholders to prevent injection
            search_books = f"SELECT * FROM book WHERE {column_attribute} = ?"
            # Pass the second argument to search for all the books containing that value
            cursor.execute(search_books, (value_of_searched,))
            # Find all the books matching the criteria
            results = cursor.fetchall()
            # If statement to determine if there are books that follow the criteria
            if len(results) == 0:
                print("There are no records found...")
                print()
            else:
                for record in results:
                    print(record)
            break
        else:
            print("Enter an existing column name...")


# Create the author table
cursor.execute('''
               CREATE TABLE IF NOT EXISTS author (
               id INTEGER PRIMARY KEY,
               name TEXT,
               country TEXT
               )
              ''')
# Insert values into author table
author_data = [(1290, 'Charles Dickens', 'England'),
               (8937, 'J.K. Rowling', 'England'),
               (2356, 'C.S. Lewis', 'Ireland'),
               (6380, 'J.R.R. Tolkien', 'South Africa'),
               (5620, 'Lewis Carroll', 'England')]
# Batch insert
cursor.executemany("INSERT OR IGNORE INTO author (id, name, country) " \
"VALUES (?, ?, ?)", author_data)
# Save table
bookstore_database.commit()


# Create function that lets user view all details of the books in all tables
def view_all_books():
    joined_tables = '''
                    SELECT
                    book.title,
                    author.name,
                    author.country
                    FROM book INNER JOIN author
                    ON book.authorID = author.id
                    '''
    cursor.execute(joined_tables)
    results = cursor.fetchall()
    print("Details")
    print("-" * 30)
    for row in results:
        title = row[0]
        name = row[1]
        country = row[2]
        print(
            f"Title: {title}\nAuthor's name: {name}\nAuthor's country:  {country}")
        print("-" * 30)


# Main logic of the program
print("Welcome to the ebookstore database! Here you can search, add,"
      " update or delete books from this database.")
print()
while True:
    try:
        print("What would you like to do? \n1. Enter book \n2. Update book \n"
              "3. Delete book \n4. Search books \n5. View details of all " \
              "books\n0. Exit")
        # Store the users choice in a variable
        user_choice = int(
            input("Enter the number correlated to your decision: "))
        # If, elif, else statements to determine what functions would be used
        if user_choice == 1:
            add_book()
        elif user_choice == 2:
            update_book()
        elif user_choice == 3:
            delete_book()
        elif user_choice == 4:
            search_book()
        elif user_choice == 5:
            view_all_books()
        elif user_choice == 0:
            print("Goodbye!")
            break
        else:
            print("Please select the number correlated to your decision...")
    except ValueError:
        print("Please use digits only...")

cursor.close()
# Close connection
bookstore_database.close()


# End of code
