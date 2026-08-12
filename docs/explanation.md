# List Operations Explanation

## Introduction

This project is a simple Python List Manager that demonstrates the use of Python functions and lists. The program allows users to add, view, and delete items through an interactive command-line interface.

## 1. Creating a List

The program creates an empty list to store items.

```python
items = []
Adding Items

The append() method is used to add a new item to the list.

items.append(item)

For example:

Before: ["Apple"]
After: ["Apple", "Banana"]

The add_item() function checks that the entered item is not empty before adding it.

3. Removing Items

The remove() method is used to delete an item from the list.

items.remove(item)

For example:

Before: ["Apple", "Banana"]
After: ["Banana"]

The remove_item() function first checks whether the item exists in the list. If the item is not found, the program displays an appropriate message.

4. Displaying Items

The program uses a for loop and the enumerate() function to display the items with numbers.

for index, item in enumerate(items, start=1):
    print(f"{index}. {item}")

Example output:

Current Items:
1. Apple
2. Banana
3. Mango
5. Checking for an Empty List

The program checks whether the list is empty using:

if not items:

If there are no items, the program displays:

The list is empty.

This prevents errors when the user tries to view or delete items from an empty list.

6. Python Functions

The project uses separate functions for different operations:

add_item() - Adds an item to the list.
remove_item() - Removes an item from the list.
display_items() - Displays all items.
main() - Controls the interactive program.

Using separate functions makes the code organized, reusable, and easier to maintain.

7. Interactive Menu

The main program provides four options:

1. Add Item
2. View Items
3. Delete Item
4. Exit

The user selects an option, and the corresponding function is called.

8. Handling Invalid Input

The program also handles invalid menu choices.

For example, if the user enters:

9

The program displays:

Invalid choice. Please select 1, 2, 3, or 4.

This makes the program more user-friendly.

9. Conclusion

This project demonstrates the basic use of Python lists, functions, loops, conditional statements, user input, and list methods. The project provides practical experience in creating a modular and interactive Python application.