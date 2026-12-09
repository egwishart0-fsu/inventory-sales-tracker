#Emily Wishart
#This program stores functions for validating products, validating SKUs, adding a product,
# recording a sale, restocking, finding and updating products.
from models import Product, Sale, Restock

#---------------------------------------------------------------------
#Validate Product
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

#---------------------------------------------------------------------
#Validate SKU
def validate_sku(new_sku, inventory):
    new_sku = new_sku.strip().upper()
    if new_sku in inventory:
        raise ValueError("SKU already exists")

#---------------------------------------------------------------------
#Validate Sale Amount
def validate_sale_amount(quantity, sale_amount):
    if sale_amount <= 0:
        raise ValueError("Sale amount must be greater than 0")
    if sale_amount > quantity:
        raise ValueError("Not enough inventory available")

#---------------------------------------------------------------------
#Add Product
def add_product(inventory):
    print("\nAdd Product")
    try:
        name = input("Enter product name: ")
        sku = input("Enter SKU: ").strip().upper()
        category = input("Enter category: ")
        price = float(input("Enter price: "))
        quantity = int(input("Enter starting quantity: "))
        validate_product(name,sku,category,price,quantity)
        validate_sku(sku, inventory)
        new_product = Product(sku,name,category,price,quantity,5,True)
        inventory[sku] = new_product
        print("New Product Added")

    except ValueError as error:
        print(error)
#---------------------------------------------------------------------
#Record Sale
def record_sale(inventory, sales_history):
    print("\nRecord Sale")
    sku = input("Enter SKU: ").strip().upper()
    product = find_product(sku, inventory)
    if product is None:
        print("Product was not found.")
        return
    try:
        sale_amount = int(input("Enter quantity sold: "))
        starting_quantity = product.quantity
        validate_sale_amount(product.quantity,sale_amount)
        subtotal = product.price * sale_amount
        product.sell(sale_amount)
        sale = Sale(product.sku,product.name,sale_amount,product.price,subtotal)
        sales_history.append(sale)
        print("\nStarting Quantity:",starting_quantity)
        print("Quantity Sold:", sale_amount)
        print("Remaining Quantity:", product.quantity)
        print("\nSales Receipt")
        print(product.name, "x",sale_amount,"@ $" + format(product.price, ".2f"),"= $" + format(subtotal, ".2f"))
    except ValueError as error:
        print("Sale Rejected:", error)

#---------------------------------------------------------------------
#Restock Inventory
def restock_inventory(inventory, restock_history):
    print("\nRestock Inventory")
    sku = input("Enter SKU: ").strip().upper()
    product = find_product(sku, inventory)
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
#---------------------------------------------------------------------
#Find Product By SKU
def find_product(sku, inventory):
    sku = sku.strip().upper()
    return inventory.get(sku)
#Search Product By SKU
def search_product(inventory):
    print("\nFind Product By SKU")
    sku = input("Enter SKU: ").strip().upper()
    product = find_product(sku, inventory)
    if product is not None:
        print("Name:", product.name)
        print("SKU:", product.sku)
        print("Category:", product.category)
        print("Price: $" + format(product.price, ".2f"))
        print("Quantity:", product.quantity)
    else:
        print("Product not found.")

#---------------------------------------------------------------------
#Find Product By Name
def find_product_name(name, inventory):
    name = name.strip().casefold()
    for product in inventory.values():
        if name in product.name.casefold():
            return product
    return None
#Search Product By Name
def search_product_name(inventory):
    print("\nFind Product By Name")
    name = input("Enter Product Name: ").strip().casefold()
    product = find_product_name(name, inventory)
    if product is not None:
        print("Name:", product.name)
        print("SKU:", product.sku)
        print("Category:", product.category)
        print("Price: $" + format(product.price, ".2f"))
        print("Quantity:", product.quantity)
    else:
        print("Product not found.")

#---------------------------------------------------------------------
#Update Product
def update_product(inventory):
    print("\nUpdate Product")
    sku = input("Enter SKU: ").strip().upper()
    product = find_product(sku, inventory)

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
