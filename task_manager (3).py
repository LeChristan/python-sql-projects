# Notes:
# 1. Use the following username and password to access the admin rights
# username: admin
# password: password
# 2. Ensure you open the whole folder for this task in VS Code otherwise the
# program will look in your root directory for the text files.

#=====importing libraries===========
import os
from datetime import datetime, date

DATETIME_STRING_FORMAT = "%Y-%m-%d"


# Change the working directory to the script's directory.
os.chdir(os.path.dirname(os.path.abspath(__file__)))
print("New working directory set to:", os.getcwd())


# Function to register a new user
def reg_user():
    '''Add a new user to the user.txt file'''
        # - Request input of a new username
    new_username = input("New Username: ")
    added_usernames = open("user.txt", "r")
    users_list = []
    with open("user.txt", "r") as user_file:
        users_list.append(user_file)
    if new_username in users_list:
        print("User has already been added.")
    else:
        # - Request input of a new password
        new_password = input("New Password: ")

        # - Request input of password confirmation.
        confirm_password = input("Confirm Password: ")


        # - Check if the new password and confirmed password are the same.
    if new_password == confirm_password:
            # - If they are the same, add them to the user.txt file,
        print("New user added")
        username_password[new_username] = new_password

        with open("user.txt", "w") as out_file:
            user_data = []
            for k in username_password:
                user_data.append(f"{k};{username_password[k]}")
            out_file.write("\n".join(user_data))

        # - Otherwise you present a relevant message.
    else:
        print("Passwords do no match")


# Function to add a task to a user
def add_task():
    while True:
        '''Allow a user to add a new task to task.txt file
            Prompt a user for the following:
             - A username of the person whom the task is assigned to,
             - A title of a task,
             - A description of the task and
             - the due date of the task.'''
        task_username = input("Name of person assigned to task: ")
        if task_username not in username_password.keys():
            print("User does not exist. Please enter a valid username")
            continue
        task_title = input("Title of Task: ")
        task_description = input("Description of Task: ")
        while True:
            try:
                task_due_date = input("Due date of task (YYYY-MM-DD): ")
                due_date_time = datetime.strptime(task_due_date, DATETIME_STRING_FORMAT)
                break

            except ValueError:
                print("Invalid datetime format. Please use the format specified")


        # Then get the current date.
        curr_date = date.today()
        ''' Add the data to the file task.txt and
            Include 'No' to indicate if the task is complete.'''
        new_task = {
            "username": task_username,
            "title": task_title,
            "description": task_description,
            "due_date": due_date_time,
            "assigned_date": curr_date,
            "completed": False
        }

        task_list.append(new_task)
        with open("tasks.txt", "w") as task_file:
            task_list_to_write = []
            for t in task_list:
                str_attrs = [
                    t['username'],
                    t['title'],
                    t['description'],
                    t['due_date'].strftime(DATETIME_STRING_FORMAT),
                    t['assigned_date'].strftime(DATETIME_STRING_FORMAT),
                    "Yes" if t['completed'] else "No"
                ]
                task_list_to_write.append(";".join(str_attrs))
            task_file.write("\n".join(task_list_to_write))
        print("Task successfully added.")
        break




# Function to view all tasks
def view_all():
    '''Reads the task from task.txt file and prints to the console in the
        format of Output 2 presented in the task pdf (i.e. includes spacing
        and labelling)
    '''

    for t in task_list:
        disp_str = f"Task: \t\t {t['title']}\n"
        disp_str += f"Assigned to: \t {t['username']}\n"
        disp_str += f"Date Assigned: \t {t['assigned_date'].strftime(DATETIME_STRING_FORMAT)}\n"
        disp_str += f"Due Date: \t {t['due_date'].strftime(DATETIME_STRING_FORMAT)}\n"
        disp_str += f"Task Description: \n {t['description']}\n"
        disp_str += f"Task complete: \n {t['completed']}"
        print(disp_str)


# Function to view only the current users tasks
def view_mine():
    '''Reads the task from task.txt file and prints to the console in the
           format of Output 2 presented in the task pdf (i.e. includes spacing
           and labelling)
        '''
    users_task = []
    for t in task_list:
        if t["username"] == curr_user:
            users_task.append(t)
    if not users_task:
        print("No task assigned for this user. ")
        return

    for index, t in enumerate(users_task):
        print(f"Task number: {index + 1}")
        disp_str = f"Task: \t\t {t['title']}\n"
        disp_str += f"Assigned to: \t {t['username']}\n"
        disp_str += f"Date Assigned: \t {t['assigned_date'].strftime(DATETIME_STRING_FORMAT)}\n"
        disp_str += f"Due Date: \t {t['due_date'].strftime(DATETIME_STRING_FORMAT)}\n"
        disp_str += f"Task Description:\n{t['description']}\n"
        disp_str += f"Completed : \t {t['completed']}"
        print(disp_str)


    while True:
        # Create a variable containing users choice
        user_choice = input("Enter (-1) to exit the [view mine]" \
        " section of the program. If you want to select a task enter "
        "the word (select): ")
        if user_choice == "-1":
            return
        elif user_choice == "select":
            user_selection = int(input("Select the task you want to "
            "edit by referring to the number of the task: "))-1
            print(users_task[user_selection])
            if users_task[user_selection]['completed']:
                print("Task cannot be edited, because it has been " \
                "completed.")
            else:
                options = input("Would you like to complete or edit the"
                                " task? Enter c to mark as complete and e" \
                                " to edit the task: ")
                if options == "c":
                    users_task[user_selection]['completed'] = True
                    print("Task marked as completed!")
                    break
                elif options == "e":
                    new_username = input("Enter new username: ")
                    if new_username in username_password:
                        users_task[user_selection]['username'] = new_username
                    else:
                        print("This task cannot be assigned to this user" \
                        "because this user has not been registered.")
                    new_date = input("What is the date you would like to" \
                    " change the task to be completed by? (yyyy-mm-dd)")

                    if new_date:
                        try:
                            users_task[user_selection]['due_date'] = datetime.strptime(new_date,
                            DATETIME_STRING_FORMAT )
                        except:
                            print("Wrong format. ")
                    # Update task text file by rewriting









# Function to generate reports
def generate_reports():
    # Empty list to store completed tasks
    completed_tasks = []
    # Empty list to store incompleted tasks
    incompleted_tasks = []
    # Check whether task is complete or not
    for task in task_list:
        if task['completed'] == True:
            completed_tasks.append(task)
        elif task['completed'] != True:
            incompleted_tasks.append(task)
    # Count all tasks generated
    amount_of_tasks = (len(task_list))
    # Count completed tasks
    amount_of_complete = str(len(completed_tasks))
    # Count incomplete tasks
    amount_of_incomplete = str(len(incompleted_tasks))
    # Current date
    today = date.today()
    # Empty list for overdue tasks
    overdue_tasks = []
    total_overdue_taks = str(len(overdue_tasks))
    # Check whether task is overdue and how many tasks are overdue
    for overdue_date in task_list:
        if overdue_date['due_date'].date() <= today:
            overdue_tasks.append(overdue_date)
    # Calculate percentage of incomplete tasks
    if amount_of_tasks == 0:
        percentage_incomplete_tasks = 0
    else:
        percentage_incomplete_tasks = (int(amount_of_incomplete)/
                                       int(amount_of_tasks)*100)
    # Calculate percentage of overdue tasks
    if amount_of_tasks == 0:
        percentage_overdue_tasks = 0
    else:
        percentage_overdue_tasks = (int(total_overdue_taks)/
                                    int(amount_of_tasks)*100)
    # Create task_overview.txt and add contents
    with open("task_overview.txt", "w", encoding="utf-8") as file_report:
        file_report.write("Total amount of tasks generated by task manager: ")
        file_report.write(str(amount_of_tasks))
        file_report.write("\n")
        file_report.write("Total number of completed tasks: ")
        file_report.write(amount_of_complete)
        file_report.write("\n")
        file_report.write("Total number of uncompleted tasks: ")
        file_report.write(amount_of_incomplete)
        file_report.write("\n")
        file_report.write("Total number of tasks that are incomplete and" \
        " overdue: ")
        file_report.write(total_overdue_taks)
        file_report.write("\n")
        file_report.write("The percentage of tasks that are incomplete: ")
        file_report.write(str(percentage_incomplete_tasks))
        file_report.write("\n")
        file_report.write("Percentage of tasks that are overdue: ")
        file_report.write(str(percentage_overdue_tasks))

    # Create user_overview.txt and contents
    # Total users registered in task manager
    total_users = len(username_password)
    # Empty list to store all tasks in task manager
    total_tasks = []
    # Loop through task list and add task to empty list
    for task in task_list:
        total_tasks.append(task)
    # Total amount of tasks created with task manager
    amount_of_tasks = len(total_tasks)
    # Create user_overview text file and contents
    with open("user_overview.txt", "w", encoding="utf-8") as user_overview_file:

            user_overview_file.write("\n")
            user_overview_file.write("Total number of users registered" \
            " with task manager: ")
            user_overview_file.write(str(total_users))
            user_overview_file.write("\n")
            user_overview_file.write("Total number of tasks generated by" \
            " task manager: ")
            user_overview_file.write(str(amount_of_tasks))
            user_overview_file.write("\n")
            user_overview_file.write("\n")
    # Start of loop for stats for each registered user
    for user in username_password:
        personal_task = []
        for user_task in task_list:
            if user_task['username'] == user:
                personal_task.append(user_task)
        # Amount of tasks assigned to specific user
        amount_of_user_tasks = len(personal_task)
        # Percentage of all tasks assigned to that specific user
        if amount_of_user_tasks == 0:
            percentage_user_assigned = 0
        else:
            percentage_user_assigned = amount_of_user_tasks/amount_of_tasks*100

        # Completed and uncompleted tasks of user
        user_complete = []
        user_incomplete = []
        for complete in personal_task:
            if complete['completed'] == True:
                user_complete.append(complete)
            elif complete['completed'] != True:
                user_incomplete.append(complete)
        amount_user_complete = len(user_complete)
        amount_user_incomplete = len(user_incomplete)
        # Percentage of completed tasks
        if amount_user_complete == 0:
            percentage_user_complete = 0
        else:
            percentage_user_complete = amount_user_complete/amount_of_user_tasks*100
        # Percentage of incompleted tasks
        if amount_user_incomplete == 0:
            percentage_user_incomplete = 0
        else:
            percentage_user_incomplete = amount_user_incomplete/amount_of_user_tasks*100
        # Tasks of user that are incomplete and overdue
        incomplete_overdue_tasks = []
        for incomplete_overdue_task in personal_task:
            if incomplete_overdue_task['due_date'].date() <= today and incomplete_overdue_task['complete'] != True:
                incomplete_overdue_tasks.append(incomplete_overdue_task)
        amount_user_incomp_overdue = len(incomplete_overdue_tasks)
        # Percentage of incomplete and overdue tasks of user
        if amount_user_incomp_overdue == 0:
            percentage_user_incomp_overdue = 0
        else:
            percentage_user_incomp_overdue = amount_user_incomp_overdue/personal_task*100
        # Add specific user stats to user_overview
        with open("user_overview.txt", "a", encoding="utf-8") as user_overview_file:
            user_overview_file.write(f"User: {user}")
            user_overview_file.write("\n")
            user_overview_file.write("Total tasks assigned to this user: ")
            user_overview_file.write(str(amount_of_user_tasks))
            user_overview_file.write("\n")
            user_overview_file.write("Percentage of all tasks assigned to this user: ")
            user_overview_file.write(str(percentage_user_assigned) + "%")
            user_overview_file.write("\n")
            user_overview_file.write("Percentage of tasks assigned to user that have been completed: ")
            user_overview_file.write(str(percentage_user_complete) + "%")
            user_overview_file.write("\n")
            user_overview_file.write("Percentage of tasks assigned to user that should be completed: ")
            user_overview_file.write(str(percentage_incomplete_tasks) + "%")
            user_overview_file.write("\n")
            user_overview_file.write("Percentage of tasks assigned to user that is incomplete and overdue: ")
            user_overview_file.write(str(percentage_user_incomp_overdue) + "%")
            user_overview_file.write("\n")
            user_overview_file.write("\n")

# Give user the option to print stats from report files
    read_or_not = input("Would you like to print out the statistics from the text file? Enter (yes) or (no): ")
    if read_or_not == "yes":
        print("Task Overview Contents: ")
        print()
        with open("task_overview.txt", "r", encoding="utf-8")as task_overview_file :
            for line in task_overview_file:
                print(line.strip())
        print()
        print("User Overview Contents: ")
        print()
        with open("user_overview.txt", "r", encoding="utf-8") as user_overview_file:
            for line in user_overview_file:
                print(line.strip())
    else:
        return


# Create tasks.txt if it doesn't exist
if not os.path.exists("tasks.txt"):
    with open("tasks.txt", "w") as default_file:
        pass

with open("tasks.txt", 'r') as task_file:
    task_data = task_file.read().split("\n")
    task_data = [t for t in task_data if t != ""]


task_list = []
for t_str in task_data:
    curr_t = {}

    # Split by semicolon and manually add each component
    task_components = t_str.split(";")
    curr_t['username'] = task_components[0]
    curr_t['title'] = task_components[1]
    curr_t['description'] = task_components[2]
    curr_t['due_date'] = datetime.strptime(task_components[3], DATETIME_STRING_FORMAT)
    curr_t['assigned_date'] = datetime.strptime(task_components[4], DATETIME_STRING_FORMAT)
    curr_t['completed'] = True if task_components[5] == "Yes" else False

    task_list.append(curr_t)


#====Login Section====
'''This code reads usernames and password from the user.txt file to
    allow a user to login.
'''
# If no user.txt file, write one with a default account
if not os.path.exists("user.txt"):
    with open("user.txt", "w") as default_file:
        default_file.write("admin;password")

# Read in user_data
with open("user.txt", 'r') as user_file:
    user_data = user_file.read().split("\n")

# Convert to a dictionary
username_password = {}
for user in user_data:
    username, password = user.split(';')
    username_password[username] = password

logged_in = False
while not logged_in:

    print("LOGIN")
    curr_user = input("Username: ")
    curr_pass = input("Password: ")
    if curr_user not in username_password.keys():
        print("User does not exist")
        continue
    elif username_password[curr_user] != curr_pass:
        print("Wrong password")
        continue
    else:
        print("Login Successful!")
        logged_in = True


while True:
    # presenting the menu to the user and
    # making sure that the user input is converted to lower case.
    print()
    menu = input('''Select one of the following Options below:
r - Registering a user
a - Adding a task
va - View all tasks
vm - View my task
gr - generate reports
ds - Display statistics
e - Exit
: ''').lower()

    if menu == 'r':
        reg_user()


    elif menu == 'a':
        add_task()


    elif menu == 'va':
        view_all()


    elif menu == 'vm':
        view_mine()

    elif menu == "gr":
        generate_reports()




    elif menu == 'ds' and curr_user == 'admin':
        '''If the user is an admin they can display statistics about number of users
            and tasks.'''
        num_users = len(username_password.keys())
        num_tasks = len(task_list)

        print("-----------------------------------")
        print(f"Number of users: \t\t {num_users}")
        print(f"Number of tasks: \t\t {num_tasks}")
        print("-----------------------------------")
        print("Task Overview Contents: ")
        print()
        generate_reports()
        with open("task_overview.txt", "r", encoding="utf-8")as task_overview_file :
            for line in task_overview_file:
                print(line.strip())
        print()
        print("User Overview Contents: ")
        print()
        with open("user_overview.txt", "r", encoding="utf-8") as user_overview_file:
            for line in user_overview_file:
                print(line.strip())

    elif menu == 'e':
        print('Goodbye!!!')
        exit()

    else:
        print("You have made a wrong choice, Please Try again")