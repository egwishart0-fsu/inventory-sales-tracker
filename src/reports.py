#Emily Wishart
#This program stores the functions that write the reports.
#------------------------------------------------------------------------------------------------------------
#Inventory Report
def inventory_report(inventory):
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
#------------------------------------------------------------------------------------------------------------
#Sales History Report
def sales_history_report(sales_history):
    print("\nSales History")
    if not sales_history:
        print("No sales recorded.")
        return
    for sale in sales_history:
        print(f"SKU: {sale.sku}, "f"Product: {sale.name}, "f"Quantity: {sale.quantity}, "
              f""f"Subtotal: ${sale.subtotal:.2f}")

#------------------------------------------------------------------------------------------------------------
#Low Stock Report
def low_stock_report(inventory):
    print("\nLow Stock Report")
    found = False
    for product in inventory.values():
        if product.is_low_stock():
            found = True
            print(f"{product.name} "f"(SKU {product.sku}) "f"- Quantity: {product.quantity}")
    if not found:
        print("No low stock products.")

#------------------------------------------------------------------------------------------------------------
#Restock History Report
def restock_history_report(restock_history):
    print("\nRestock History")
    if not restock_history:
        print("No restocks recorded.")
        return
    for item in restock_history:
        print(f"SKU: {item.sku}, "f"Product: {item.name}, "f"Quantity Added: {item.quantity}")

#------------------------------------------------------------------------------------------------------------
#Total Revenue Report
def total_revenue_report(sales_history):
    total = 0
    for sale in sales_history:
        total += sale.subtotal
    print(f"\nTotal Revenue: ${total:.2f}")

#------------------------------------------------------------------------------------------------------------
#Best Seller Report
def best_seller_report(sales_history):
    totals = {}
    for sale in sales_history:
        if sale.name not in totals:
            totals[sale.name] = 0
        totals[sale.name] += sale.quantity
    if not totals:
        print("No sales recorded.")
        return
    best = max(totals, key=totals.get)
    print(f"Best Seller: {best} "f"({totals[best]} units sold)")

#------------------------------------------------------------------------------------------------------------
#Recursive Units Sold Report
def recursive_units_sold(sales, index=0):
    #Base case
    if index == len(sales):
        return 0
    #Recursive case
    return sales[index].quantity + recursive_units_sold(sales,index + 1)
