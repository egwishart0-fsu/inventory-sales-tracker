#Emily Wishart
#This program is used for saving and loading products.
import json
from models import Product

def save_products(inventory):
    products_data = {}
    for sku, product in inventory.items():
        products_data[sku] = product.to_dict()
    with open("../data/products.json","w") as file:

        json.dump(products_data,file,indent=4)

def load_products():
    try:
        with open("../data/products.json","r") as file:
            products_data = json.load(file)
        inventory = {}
        for sku, product_data in products_data.items():
            inventory[sku] = Product(
                product_data["sku"],
                product_data["name"],
                product_data["category"],
                product_data["price"],
                product_data["quantity"],
                product_data["low_stock"],
                product_data["active"]
            )
        return inventory

    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print("Error: Invalid JSON data.")
        return {}