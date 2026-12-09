#Emily Wishart
#This program tests the main program to make sure it works correctly
#-----------------------------------------------------------------------------------------
from src.models import Product, Sale, Restock
#-----------------------------------------------------------------------------------------
print("\nTest 1: valid sale")
product = Product("001", "Mug", "Kitchenware", 8.50, 10)
product.sell(4)

print("Expected: 6")
print("Actual:", product.quantity)

#-----------------------------------------------------------------------------------------
print("\nTest 2: invalid sale")
product = Product("001", "Mug", "Kitchenware", 8.50, 10)
try:
    product.sell(0)
except ValueError as error:
    print("Expected: error message")
    print("Actual:", error)

#-----------------------------------------------------------------------------------------
print("\nTest 3: product dictionary")
product = Product("001","Mug","Kitchenware",8.50,10)
data = product.to_dict()
print("Expected SKU: 001")
print("Actual:", data["sku"])

#-----------------------------------------------------------------------------------------
print("\nTest 4: sale object")
sale = Sale("001","Mug",2,8.50,17.00)
print("Expected Quantity: 2")
print("Actual:", sale.quantity)

#-----------------------------------------------------------------------------------------
print("\nTest 5: oversell attempt")
product = Product("001", "Mug", "Kitchenware", 8.50, 10)
try:
    product.sell(20)
except ValueError as error:
    print("Expected: error message")
    print("Actual:", error)
    print("Quantity Remains:", product.quantity)

#-----------------------------------------------------------------------------------------
print("\nTest 6: low stock")
product = Product("001", "Mug", "Kitchenware", 8.50, 5)
print("Expected: True")
print("Actual:", product.is_low_stock())

#-----------------------------------------------------------------------------------------
print("\nTest 7: not low stock")
product = Product("001", "Mug", "Kitchenware", 8.50, 20)
print("Expected: False")
print("Actual:", product.is_low_stock())

#-----------------------------------------------------------------------------------------
print("\nTest 8: valid restock")
restock = Restock("001","Mug",15)
print("Expected: 15")
print("Actual:", restock.quantity)
#-----------------------------------------------------------------------------------------
print("\nTest 9: invalid restock")
try:
    product.restock(0)
except ValueError as error:
    print("Expected: error message")
    print("Actual:", error)
#-----------------------------------------------------------------------------------------
print("\nTest 10: restock object")
restock = Restock("001","Mug",15)
print("Expected Quantity: 15")
print("Actual:", restock.quantity)