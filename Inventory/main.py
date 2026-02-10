import csv
import os

FILENAME = 'inventory.csv'

def initialize_inventory():
    if not os.path.exists(FILENAME):
        with open(FILENAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['ID', 'Name', 'Quantity', 'Price'])

def get_valid_input(prompt, validation_type):
    """Helper function to validate user input based on type."""
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            return None  # Allow empty input for updates
        
        if validation_type == "int":
            if user_input.isdigit():
                return user_input
            print("Invalid input! Please enter a whole number (e.g., 10).")
        
        elif validation_type == "float":
            try:
                float(user_input)
                return user_input
            except ValueError:
                print("Invalid input! Please enter a decimal number (e.g., 99.99).")
        
        elif validation_type == "text":
            if user_input:
                return user_input
            print("This field cannot be empty.")

def add_item():
    print("\n--- Adding New Item ---")
    item_id = get_valid_input("Enter Item ID (Numbers only): ", "int")
    name = get_valid_input("Enter Item Name: ", "text")
    qty = get_valid_input("Enter Quantity: ", "int")
    price = get_valid_input("Enter Price: ", "float")
    
    with open(FILENAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([item_id, name, qty, price])
    print(f"Item '{name}' added successfully.")

def update_item():
    item_id = input("Enter the ID of the item to update: ")
    rows = []
    found = False
    
    if not os.path.exists(FILENAME):
        print("Inventory file not found.")
        return

    with open(FILENAME, mode='r', newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row['ID'] == item_id:
                print(f"Updating {row['Name']}. Leave blank to keep current value.")
                new_qty = get_valid_input(f"New Quantity (Current: {row['Quantity']}): ", "int")
                new_price = get_valid_input(f"New Price (Current: {row['Price']}): ", "float")
                
                if new_qty: row['Quantity'] = new_qty
                if new_price: row['Price'] = new_price
                found = True
            rows.append(row)
    
    if found:
        with open(FILENAME, mode='w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=['ID', 'Name', 'Quantity', 'Price'])
            writer.writeheader()
            writer.writerows(rows)
        print("Item updated successfully.")
    else:
        print("Item ID not found.")

# [Helper functions for Delete and View remain the same as previous version]
def view_inventory():
    print("\n--- Current Inventory ---")
    if not os.path.exists(FILENAME):
        print("No items found.")
        return
    with open(FILENAME, mode='r', newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(f"ID: {row['ID']} | Name: {row['Name']} | Qty: {row['Quantity']} | Price: ${row['Price']}")

def delete_item():
    item_id = input("Enter the ID of the item to delete: ")
    rows = []
    found = False
    if not os.path.exists(FILENAME): return

    with open(FILENAME, mode='r', newline='') as file:
        reader = list(csv.DictReader(file))
        rows = [row for row in reader if row['ID'] != item_id]
        if len(rows) < len(reader): found = True

    with open(FILENAME, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['ID', 'Name', 'Quantity', 'Price'])
        writer.writeheader()
        writer.writerows(rows)
    print("Item deleted." if found else "Item ID not found.")

def main():
    initialize_inventory()
    while True:
        print("\n1. Add | 2. Update | 3. Delete | 4. View | 5. Exit")
        choice = input("Option: ")
        if choice == '1': add_item()
        elif choice == '2': update_item()
        elif choice == '3': delete_item()
        elif choice == '4': view_inventory()
        elif choice == '5': break
        else: print("Invalid option.")

if __name__ == "__main__":
    main()