#user defined functions load_inventory, display inventory, update inventory, main
#System defined functions print, input, len, 
#import os and json
#def loadi inventory, save inventory, add item, update inventory, display inventory, main
#for loop and if loop and while loop

import json
import os

def load_inventory():
    """Load inventory from file or return empty dictionary if the file doesnot exist"""
    if os.path.exists("inventory.json"):
        with open("inventory.json", "r") as file:
            return json.load(file)
    return{}

def save_inventory(inventory):
    """Save inventory to file"""
    with open("inventory.json", "w") as file:
        json.dump(inventory,file)
    
def add_item(inventory):
    """Add new items to the inventory"""
    item_ID = input("Enter item ID: ")
    if item_ID in inventory : #if statement
        print("Item already exists")
        return

    name = input("Enter item name: ")
    price = float(input("Enter the item price: "))
    quantity = int(input("Enter item quantity: "))

    inventory[item_ID]= {
        "name": name,
        "price": price,
        "quantity": quantity
    }
    print(f"Item {name} added successfully")
    
def update_item(inventory):
    """Updating existing item quantity"""
    item_ID = input("Enter item ID to update: ")
    if item_ID not in inventory:
        print("Item not found")
        return
    
    print(f"Current quantity:  {inventory[item_ID]['quantity']} ")
    new_quantity = input("Enter new quantity: ")
    inventory[item_ID]['quantity'] = new_quantity
    print("Item updated successfuly")
    
def display_inventory(inventory):
    """Display all items in inventory"""
    if not inventory:
        print("Empty inventory!")
        return
    
    print("\n Current inventory")
    print("-"*40)
    print(f"{'ID': <10}{'name':<10}{'quantity':<10}{'price': <20}")
    print("-"*40)
    
    for item_ID, details in inventory.items():
        print(f"{item_ID:<10}{details['name']: <20}${details['price']:<9.2f}{details['quantity']:<10}")

def main():
    """Main program inventory"""
    inventory = load_inventory()
    while True:    
        print("\n Inventory Management System")
        print("1. Add item")
        print("2. Update item quantity")
        print("3. View Inventory")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == "1":
            add_item(inventory)
        elif choice == "2":
            update_item(inventory)
        elif choice == "3":
            display_inventory(inventory)
        elif choice == "4":
            save_inventory(inventory)
            print("Inventory saved! Exiting program")
            break
        else:
            print("Invalid choice. Please try again")

if __name__ == "__main__":
    main()
   