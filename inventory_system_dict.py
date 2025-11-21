inventory = {}
print("Welcome to the inventory system:")
print(f"Current Inventory: {inventory}")

while True:
    choose = int(input("1.Add Item" \
    "2.Update Item" \
    "3.Remove Item" \
    "4.View Inventory" \
    "5. Exit"))

    if choose == 1:
        item_name = input("Enter item name: ")
        quantity = int(input("Enter quantity"))
        inventory[item_name] = quantity
        print(f"Item added successfully.")

    elif choose == 2:
        item_name = input("Enter item name to update: ")
        if item_name in inventory:
            quantity = int(input("Enter new quantity: "))
            inventory[item_name] = quantity
            print("Item updated successfully.")
        else:
            print("Item not in inventory.")
    
    elif choose == 3:
        item_name = input("Enter item name to remove: ")
        inventory.pop(item_name)
        print("Item successfully removed.")

    elif choose == 4:
        print(inventory)

    elif choose == 5:
        print("Thank you.")
        break
