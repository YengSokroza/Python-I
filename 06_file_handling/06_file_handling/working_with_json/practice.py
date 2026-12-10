
"""
====================================================
Practical Exercise: User Management System using API
====================================================

Objective:
Practice fetching API data, working with JSON,
accessing dictionaries, searching data, and exporting
information into a CSV file.

API Endpoint:
https://jsonplaceholder.typicode.com/users

"""

import requests
import csv

# ==================================================
# STEP 1: FETCH DATA FROM API
# ==================================================

# TODO:
# 1. Send a GET request to the API endpoint.
# 2. Check whether the response status code is 200.
# 3. Convert the JSON response into Python data.
# 4. Store the retrieved data in a variable named "users".
# 5. Display a success message if the request is successful.
# 6. If the request fails, display an error message and initialize users as an empty list.


# ==================================================
# STEP 2: DISPLAY MENU
# ==================================================

# TODO:
# 1. Use while True to keep displaying the menu.
# 2. Display the following options.
# 3. Ask the user to enter their choice.

while True:
    print("\n===== USER MANAGEMENT SYSTEM =====")
    print("1. Display All Users")
    print("2. Search User")
    print("3. Count Total Users")
    print("4. Export Users to CSV")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # ==================================================
    # OPTION 1: DISPLAY ALL USERS
    # ==================================================

    # TODO:
    # 1. Loop through all users using a for loop.
    # 2. Display each user's:
    #    - Name
    #    - Username
    #    - Email
    #    - City
    # 3. Access the city from the nested address dictionary.


    # ==================================================
    # OPTION 2: SEARCH USER
    # ==================================================

    # TODO:
    # 1. Ask the user to enter a username to search.
    # 2. Initialize a variable named "found" as False.
    # 3. Loop through all users.
    # 4. Compare the entered username with the username from the API data (Convert to lowercase for easy comparision).
    # 5. If a match is found:
    #    - Display "User Found!"
    #    - Display the user's name, email, phone, and city.
    #    - Set found to True.
    #    - Stop searching using break.
    # 6. If no match is found, display "User not found!".


    # ==================================================
    # OPTION 3: COUNT TOTAL USERS
    # ==================================================

    # TODO:
    # 1. Use len() to count the total number of users.
    # 2. Display the total number of users.


    # ==================================================
    # OPTION 4: EXPORT USERS TO CSV
    # ==================================================

    # TODO:
    # 1. Create a list of CSV fieldnames:
    #    - id
    #    - name
    #    - username
    #    - email
    #    - phone
    #    - website
    
    # 2. Open "users.csv" in write ("w") mode.
    # 3. Use newline="" to prevent extra blank lines.
    # 4. Create a CSV DictWriter using the fieldnames.
    # 5. Write the header using writeheader().
    # 6. Loop through all users.
    # 7. Write each user's information into the CSV file.
    # 8. Display a success message after exporting.


    # ==================================================
    # OPTION 5: EXIT PROGRAM
    # ==================================================

    # TODO:
    # 1. Display a thank-you message.
    # 2. Stop the while loop using break.


    # ==================================================
    # INVALID MENU OPTION
    # ==================================================

    # TODO:
    # 1. If the user enters an invalid choice,
    #    display "Invalid choice! Please try again."
