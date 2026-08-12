def add_item(items, item):
    """Add an item to the list."""
    if item.strip():
        items.append(item.strip())
        return True
    return False


def remove_item(items, item):
    """Remove an item from the list."""
    if item in items:
        items.remove(item)
        return True
    return False


def display_items(items):
    """Display all items in the list."""
    if not items:
        print("The list is empty.")
        return

    print("\nCurrent Items:")
    for index, item in enumerate(items, start=1):
        print(f"{index}. {item}")