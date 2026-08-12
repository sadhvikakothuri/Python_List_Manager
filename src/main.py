from utils import add_item, remove_item, display_items
def main():
    """Run the interactive item list manager."""
    items = []

    while True:
        print("\n===== Item List Manager =====")
        print("1. Add Item")
        print("2. View Items")
        print("3. Delete Item")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            item = input("Enter item to add: ")

            if add_item(items, item):
                print("Item added successfully!")
            else:
                print("Item cannot be empty.")

        elif choice == "2":
            display_items(items)

        elif choice == "3":
            if not items:
                print("The list is empty.")
                continue

            item = input("Enter item to delete: ")

            if remove_item(items, item):
                print("Item deleted successfully!")
            else:
                print("Item not found.")

        elif choice == "4":
            print("Thank you for using Item List Manager!")
            break

        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()