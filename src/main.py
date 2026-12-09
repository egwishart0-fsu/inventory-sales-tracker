# Inventory Sales Tracker
# Emily Wishart
# This program imports models, inventory, reports and storage for a small pottery business.
# It provides a menu to choose from all the functions created for the business.
#---------------------------------------------------------------------------------------------
from models import Product
from inventory import (add_product, record_sale, restock_inventory, search_product, search_product_name, update_product)
from reports import (inventory_report, sales_history_report, low_stock_report, restock_history_report,
                     total_revenue_report, best_seller_report, recursive_units_sold)
from storage import (save_products, load_products)

# Product inventory
inventory = {
    "001": Product("001","Mug","Kitchenware",8.50,100,5,True),
    "002": Product("002","Bowl","Kitchenware",6.50,85,10,True),
    "003": Product("003","Teapot","Kitchenware",25.00,30,5,True)
}
#------------------------------------------------------------------------------------------
sales_history = []
restock_history = []
# -----------------------------------------------------------------------------------------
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
    print("8. Low Stock Report")
    print("9. Restock History Report")
    print("10. Total Revenue Report")
    print("11. Recursive Units Sold")
    print("12. Sales History")
    print("13. Best seller")
    print("14. Save Data")
    print("15. Load Data")
    print("16. Quit")

# --------------------------------------------------
# Main Program
def main():
    global inventory
    while True:
        display_menu()
        choice = input("Enter a number from the menu options: ")
        if choice == "1":
            inventory_report(inventory)
        elif choice == "2":
            add_product(inventory)
        elif choice == "3":
            record_sale(inventory, sales_history)
        elif choice == "4":
            restock_inventory(inventory, restock_history)
        elif choice == "5":
            search_product(inventory)
        elif choice == "6":
            search_product_name(inventory)
        elif choice == "7":
            update_product(inventory)
        elif choice == "8":
            low_stock_report(inventory)
        elif choice == "9":
            restock_history_report(restock_history)
        elif choice == "10":
            total_revenue_report(sales_history)
        elif choice == "11":
            print("Total Units Sold:", recursive_units_sold(sales_history))
        elif choice == "12":
            sales_history_report(sales_history)
        elif choice == "13":
            best_seller_report(sales_history)
        elif choice == "14":
            save_products(inventory)
            print("Products have been saved")
        elif choice == "15":
            inventory = load_products()
            print("Products have been loaded")
        elif choice == "16":
            print("Program Closed")
            break
        else:
            print("Invalid option. Try again.")
if __name__ == "__main__":
    inventory = load_products() or inventory
    main()
