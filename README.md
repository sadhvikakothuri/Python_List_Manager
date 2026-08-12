# Python List Manager

## Project Description

Python List Manager is a simple command-line application developed using Python functions and lists. The application allows users to add, view, and delete items from a collection.

This project demonstrates the basic concepts of Python functions, lists, loops, conditional statements, user input, and modular programming.

## Features

- Add items to the list
- View all items
- Delete items from the list
- Handle empty lists
- Handle invalid menu choices
- Use reusable functions
- Interactive command-line interface
- Simple and modular code structure

## Technologies Used

- Python 3
- Python Lists
- Python Functions
- VS Code
- Git and GitHub

## Project Structure

```text
Python List Manager
│
├── README.md
│
├── src
│   ├── main.py
│   └── utils.py
│
├── docs
│   ├── explanation.md
│   └── program_output.txt
│
└── tests
    └── test_utils.py
    Functions Used
add_item()

Adds a new item to the list using the append() method.

remove_item()

Removes an existing item from the list using the remove() method.

display_items()

Displays all items in the list with numbers.

main()

Controls the interactive command-line interface.

How to Run the Application
Step 1: Open the Project

Open the Python List Manager folder in VS Code.

Step 2: Open the Terminal

In VS Code, select:

Terminal → New Terminal
Step 3: Run the Program

Enter the following command:

python src\main.py

Press Enter.

Menu Options

The application provides four options:

1. Add Item
2. View Items
3. Delete Item
4. Exit
Add Item

Select option 1 and enter the item you want to add.

Example:

Enter your choice: 1
Enter item to add: Apple
Item added successfully!
View Items

Select option 2 to display the current items.

Example:

Current Items:
1. Apple
2. Banana
Delete Item

Select option 3 and enter the item you want to delete.

Example:

Enter your choice: 3
Enter item to delete: Apple
Item deleted successfully!
Exit

Select option 4 to exit the application.

Example:

Enter your choice: 4
Thank you for using Item List Manager!
Error Handling

The program handles the following situations:

Empty list
Empty item input
Item not found
Invalid menu choice

For example:

Invalid choice. Please select 1, 2, 3, or 4.
Testing

The tests/test_utils.py file contains test cases for:

Adding an item
Removing an item
Removing an item that does not exist
Adding an empty item
Documentation

The docs folder contains:

explanation.md - Explanation of Python list operations
program_output.txt - Example output from the application
Conclusion

The Python List Manager project demonstrates how Python functions and lists can be used to create a simple, reusable, and interactive command-line application.

This project provides practical experience with list operations, functions, loops, conditional statements, user input, error handling, and basic project organization.


