# Inventory Sales Tracker
# Emily Wishart
# Week 7
# This program validates information, stores inventory, and runs sales for a small pottery business.
#---------------------------------------------------------------------------------------------
# Product inventory
inventory = [
    {
        "name": "Mug",
        "sku": "001",
        "category": "Kitchenware",
        "price": 8.50,
        "quantity": 100,
        "low_stock": 5,
        "active": True
    },
    {
        "name": "Bowl",
        "sku": "002",
        "category": "Kitchenware",
        "price": 6.50,
        "quantity": 85,
        "low_stock": 10,
        "active": True
    },
    {
        "name": "Teapot",
        "sku": "003",
        "category": "Kitchenware",
        "price": 25.00,
        "quantity": 30,
        "low_stock": 5,
        "active": True
    }
]
#--------------------------------------------------------------------------------------
# Validate Product Information
def validate_product(name, sku, category, price, quantity):
    if name.strip() == "":
        raise ValueError("Name cannot be blank")
    if sku.strip() == "":
        raise ValueError("SKU cannot be blank")
    if category.strip() == "":
        raise ValueError("Category cannot be blank")
    if price <= 0:
        raise ValueError("Price must be greater than 0")
    if quantity < 0:
        raise ValueError("Quantity must be greater than or equal to 0")

def validate_sku(new_sku):
    new_sku = new_sku.strip().upper()
    for product in inventory:
        if product["sku"].upper() == new_sku:
            raise ValueError("SKU already exists")

def validate_sale_amount(quantity, sale_amount):
    if sale_amount <= 0:
        raise ValueError("Sale amount must be greater than 0")
    if sale_amount > quantity:
        raise ValueError("Not enough inventory available")
#-------------------------------------------------------------------------------------------
# Inventory report
def inventory_report():
    print("\nInventory Report")
    for product in inventory:
        print(
            f"Name: {product['name']}, "
            f"SKU: {product['sku']}, "
            f"Category: {product['category']}, "
            f"Price: ${product['price']:.2f}, "
            f"Quantity: {product['quantity']}"
        )
        if product["quantity"] <= product["low_stock"]:
            print("LOW STOCK WARNING")

#--------------------------------------------------------------------------------------------------------
#Find product by SKU
def find_product(sku):
    sku = sku.strip().upper()
    for product in inventory:
        if product["sku"].upper() == sku:
            return product
    return None
#--------------------------------------------------------------------------------------------------------
#Find product by name
def find_product_name(name):
    name = name.strip().casefold()
    for product in inventory:
        if name in product["name"].casefold():
            return product
    return None

#--------------------------------------------------------------------------------------------------------
#Search product by SKU
def search_product():
    print("\nFind Product By SKU")
    sku = input("Enter SKU: ").strip().upper()
    product = find_product(sku)
    if product is not None:
        print("Name:", product["name"])
        print("SKU:", product["sku"])
        print("Category:", product["category"])
        print("Price: $" + format(product["price"], ".2f"))
        print("Quantity:", product["quantity"])
    else:
        print("Product not found.")
#--------------------------------------------------------------------------------------------------------
#Search product by name
def search_product_name():
    print("\nFind Product By Name")
    name = input("Enter Product Name: ").strip().casefold()
    product = find_product_name(name)
    if product is not None:
        print("Name:", product["name"])
        print("SKU:", product["sku"])
        print("Category:", product["category"])
        print("Price: $" + format(product["price"], ".2f"))
        print("Quantity:", product["quantity"])
    else:
        print("Product not found.")

#---------------------------------------------------------------------------------------------------------
#Add product
def add_product():
    print("\nAdd Product")
    try:
        name = input("Enter product name: ")
        sku = input("Enter SKU: ").strip().upper()
        category = input("Enter category: ")
        price = float(input("Enter price: "))
        quantity = int(input("Enter starting quantity: "))
        validate_product(name,sku,category,price,quantity)
        validate_sku(sku)
        new_product = {
            "name": name,
            "sku": sku,
            "category": category,
            "price": price,
            "quantity": quantity,
            "low_stock": 5,
            "active": True
        }
        inventory.append(new_product)
        print("New Product Added")

    except ValueError as error:
        print(error)

#----------------------------------------------------------------------------------------------
# Record a Sale
def record_sale():
    print("\nRecord Sale")
    sku = input("Enter SKU: ").strip().upper()
    product = find_product(sku)

    if product is None:
        print("Product was not found.")
        return

    try:
        sale_amount = int(input("Enter quantity sold: "))
        validate_sale_amount(product["quantity"],sale_amount)
        subtotal = product["price"] * sale_amount

        print("\nStarting Quantity:",product["quantity"])

        product["quantity"] -= sale_amount

        print("Quantity Sold:", sale_amount)
        print("Remaining Quantity:",
              product["quantity"])

        print("\nSales Receipt")
        print(product["name"], "x",sale_amount,"@ $" + format(product["price"], ".2f"),"= $" + format(subtotal, ".2f"))

    except ValueError as error:
        print("Sale Rejected:", error)

#-------------------------------------------------------------------------------------------------------
# Restock Inventory
def restock_inventory():
    print("\nRestock Inventory")
    sku = input("Enter SKU: ").strip().upper()
    product = find_product(sku)

    if product is None:
        print("Product was not found")
        return

    try:
        amount = int(input("Enter restock amount: "))
        if amount <= 0:
            raise ValueError("Restock amount must be greater than 0")
        print("Starting Quantity:", product["quantity"])
        product["quantity"] += amount
        print("Restocked:", amount)
        print("New Quantity:", product["quantity"])
    except ValueError as error:
        print("Error:", error)

# --------------------------------------------------
# Save and Load
def save_data():
    print("\nSave feature coming in future milestone.")
def load_data():
    print("\nLoad feature coming in future milestone.")

# --------------------------------------------------
# Menu
def display_menu():
    print("\n")
    print("INVENTORY SALES TRACKER")
    print("1. Inventory Report")
    print("2. Add Product")
    print("3. Record Sale")
    print("4. Restock Inventory")
    print("5. Find Product by SKU")
    print("6. Find Product by Name")
    print("7. Save Data")
    print("8. Load Data")
    print("9. Quit")

# --------------------------------------------------
# Main Program
def main():
    while True:
        display_menu()
        choice = input("Enter a number from the menu options: ")
        if choice == "1":
            inventory_report()
        elif choice == "2":
            add_product()
        elif choice == "3":
            record_sale()
        elif choice == "4":
            restock_inventory()
        elif choice == "5":
            search_product()
        elif choice == "6":
            search_product_name()
        elif choice == "7":
            save_data()
        elif choice == "8":
            load_data()
        elif choice == "9":
            print("Program Closed")
            break
        else:
            print("Invalid option. Try again.")
main()
