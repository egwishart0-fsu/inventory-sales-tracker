# Inventory Sales Tracker
# Emily Wishart
# Week 7
# This program validates information, stores inventory, and runs sales for a small pottery business.
#---------------------------------------------------------------------------------------------
from models import (Product, Sale, Restock)
from storage import save_products, load_products

# Product inventory
inventory = {
    "001": Product("001","Mug","Kitchenware",8.50,100,5,True),
    "002": Product("002","Bowl","Kitchenware",6.50,85,10,True),
    "003": Product("003","Teapot","Kitchenware",25.00,30,5,True)
}
#------------------------------------------------------------------------------------------
sales_history = []
restock_history = []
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
    if new_sku in inventory:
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
    for sku, product in inventory.items():
        print(
            f"Name: {product.name}, "
            f"SKU: {product.sku}, "
            f"Category: {product.category}, "
            f"Price: ${product.price:.2f}, "
            f"Quantity: {product.quantity}"
        )
        if product.is_low_stock():
            print("LOW STOCK WARNING")

#--------------------------------------------------------------------------------------------------------
#Find product by SKU
def find_product(sku):
    sku = sku.strip().upper()
    return inventory.get(sku)
#--------------------------------------------------------------------------------------------------------
#Find product by name
def find_product_name(name):
    name = name.strip().casefold()
    for product in inventory.values():
        if name in product.name.casefold():
            return product
    return None

#--------------------------------------------------------------------------------------------------------
#Search product by SKU
def search_product():
    print("\nFind Product By SKU")
    sku = input("Enter SKU: ").strip().upper()
    product = find_product(sku)
    if product is not None:
        print("Name:", product.name)
        print("SKU:", product.sku)
        print("Category:", product.category)
        print("Price: $" + format(product.price, ".2f"))
        print("Quantity:", product.quantity)
    else:
        print("Product not found.")
#--------------------------------------------------------------------------------------------------------
#Search product by name
def search_product_name():
    print("\nFind Product By Name")
    name = input("Enter Product Name: ").strip().casefold()
    product = find_product_name(name)
    if product is not None:
        print("Name:", product.name)
        print("SKU:", product.sku)
        print("Category:", product.category)
        print("Price: $" + format(product.price, ".2f"))
        print("Quantity:", product.quantity)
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
        new_product = Product(sku,name,category,price,quantity,5,True)
        inventory[sku] = new_product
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
        starting_quantity = product.quantity
        validate_sale_amount(product.quantity,sale_amount)
        subtotal = product.price * sale_amount
        product.sell(sale_amount)
        sale = Sale(
            product.sku,
            product.name,
            sale_amount,
            product.price,
            subtotal
        )
        sales_history.append(sale)

        print("\nStarting Quantity:",starting_quantity)

        print("Quantity Sold:", sale_amount)
        print("Remaining Quantity:", product.quantity)

        print("\nSales Receipt")
        print(product.name, "x",sale_amount,"@ $" + format(product.price, ".2f"),"= $" + format(subtotal, ".2f"))

    except ValueError as error:
        print("Sale Rejected:", error)
#------------------------------------------------------------------------------------------
def sales_history_report():
    print("\nSales History")
    if not sales_history:
        print("No sales recorded.")
        return
    for sale in sales_history:

        print(
            f"SKU: {sale.sku}, "
            f"Product: {sale.name}, "
            f"Quantity: {sale.quantity}, "
            f"Subtotal: ${sale.subtotal:.2f}"
        )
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
        starting_quantity = product.quantity
        if amount <= 0:
            raise ValueError("Restock amount must be greater than 0")
        print("Starting Quantity:", starting_quantity)
        product.restock(amount)
        restock = Restock(product.sku,product.name,amount)
        restock_history.append(restock)
        print("Restocked:", amount)
        print("New Quantity:", product.quantity)
    except ValueError as error:
        print("Error:", error)
#-----------------------------------------------------------------------
#Update Product
def update_product():
    print("\nUpdate Product")
    sku = input("Enter SKU: ").strip().upper()
    product = find_product(sku)

    if product is None:
        print("Product not found.")
        return
    new_name = input(f"Name ({product.name}): ")
    new_category = input(f"Category ({product.category}): ")
    new_price = input(f"Price ({product.price}): ")

    if new_name:
        product.name = new_name
    if new_category:
        product.category = new_category
    if new_price:
        product.price = float(new_price)
    print("Product updated.")

# ---------------------------------------------------------------------
# Save
def save_data():
    try:
        save_products(inventory)
        print("Products saved successfully.")
    except Exception as error:
        print("Save failed:", error)
#----------------------------------------------------------------------
# Load
def load_data():
    global inventory
    try:
        inventory = load_products()
        print("Products loaded successfully.")
    except Exception as error:
        print("Load failed:", error)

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
    print("7. Update Product")
    print("8. Sales History")
    print("9. Save Data")
    print("10. Load Data")
    print("11. Quit")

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
            update_product()
        elif choice == "8":
            sales_history_report()
        elif choice == "9":
            save_data()
        elif choice == "10":
            load_data()
        elif choice == "11":
            print("Program Closed")
            break
        else:
            print("Invalid option. Try again.")
if __name__ == "__main__":
    inventory = load_products() or inventory
    main()
