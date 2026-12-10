Inventory-sales-tracker 
------------------------------------------------------------------------------------------------------------------------
Emily Wishart,
Semester Project: Small Store

Project Overview
------------------------------------------------------------------------------------------------------------------------
The purpose of this project is to store information for a small business using python. The programs created in this project allow the user to select from a menu to record sales, track inventory, add and update products, restock, and report on all business actions, sales, and product information.

How to run the program
------------------------------------------------------------------------------------------------------------------------
Navigate to the src folder and open main.py. From this program you will be presented with menu options for every function available. Simply type the number matching your desired action and input the required information. Once you are done you may also save, load, and finally quit the program from the menu options.

To run the tests, navigate to the tests folder, open test_product.py, and run.

To view the current data, navigate to the data folder and open the json file.

Repository Structure
------------------------------------------------------------------------------------------------------------------------
inventory-sales-tracker/

data/
    products.json
    
src/
    main.py,
    models.py,
    inventory.py,
    reports.py,
    storage.py,

tests/
    test_products.py

README.md,
.gitignore


Weekly Progress Reports:
------------------------------------------------------------------------------------------------------------------------
Week 2
------------------------------------------------------------------------------------------------------------------------
Progress: Created an initial prototype, with a price, and subtotal calculation.

Week 3
------------------------------------------------------------------------------------------------------------------------
Progress: Added 2 more products, along with product detail information, stock, and sales.

-----Product detail Information-----
SKU: product unique identification number
Name: name of product
Category: type of product
Unit Price: price of one product
Quantity: current quantity in stock
Low-Stock Threshold: minimum quantity in stock before considered "low in stock"
Active Status: whether product is being sold or not

-----State Trace for restock and sale-----
Product: Teapot
Starting Quantity: 30
Restocked: 10
New Quantity: 40

Record Sale
Product: Mug
Starting Quantity: 100
Quantity Sold: 3
Remaining Quantity: 97

-----Expected Output below after restock and sale, matched the actual output-----
Inventory Report
Name: Mug , SKU: 001 , Category: Kitchenware , Price: $ 8.50 , Quantity: 97
Name: Bowl , SKU: 002 , Category: Kitchenware , Price: $ 6.50 , Quantity: 85
Name: Teapot , SKU: 003 , Category: Kitchenware , Price: $ 25.00 , Quantity: 40

Sales Receipt
Mug x 3 @ $8.50 = $25.50

Week 4
---------------------------------------------------------------------------------------------------------------------------
Progress: Created validation check for nonempty SKU/name/category, positive price, nonnegative inventory, and positive sales 
quantity. Also added a check for existing duplicates for a new SKU. Rejected sales higher than the available quantity which cancels sale.

Test 1: Duplicate SKU, valid sale, and blank name. Expect an error message for duplicate SKU and blank name. Expect sale to run and report subtotal. Actual results matched expected results.

#only pasted meaningful outputs

Product Validation
Mug: Product Information is Valid
Bowl: Product Information is Valid
Teapot: Invalid: Name cannot be blank
New SKU rejected: duplicate SKU already exists

Record Sale
Product: Mug
Starting Quantity: 100
Quantity Sold: 3
Remaining Quantity: 97

Sales Receipt
Mug x 3 @ $8.50 = $25.50

Test 2: Oversell attempt, expect sale to be rejected. Actual results matched expected results.

#meaningful outputs
Record Sale
Sale Rejected: Invalid Sale Amount

Week 5
------------------------------------------------------------------------------------------------------------------------
Progress: Reworked inventory into a list format so that a new product can be added by appending the list. Added a menu at the bottom with number options to view inventory, add product, record a sale, restock, save, load, and quit. From the number entered the program will run the according function. I also defined the menu as the main function. Each menu option was tested and works as expected.

Menu
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Save Data
6. Load Data
7. Quit

Week 6
------------------------------------------------------------------------------------------------------------------------
Progress: Added to menu to allow the user to find a product with SKU. The menu repeats itself after every function request until the user inputs the "Quit", which will stop the program. The functions are all separate. The menu was simplified to call on a function instead of containing each within its loop.

Acceptance check: Add a product, restock it, sell part of it, view the result, and quit without an exception.

INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Save Data
7. Load Data
8. Quit
Enter a number from the menu options: 2

Add Product
Enter product name: Plate
Enter SKU: 004
Enter category: Kitchenware
Enter price: 5.00
Enter starting quantity: 50
New Product Added


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Save Data
7. Load Data
8. Quit
Enter a number from the menu options: 4

Restock Inventory
Enter SKU: 004
Enter restock amount: 5
Starting Quantity: 50
Restocked: 5
New Quantity: 55


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Save Data
7. Load Data
8. Quit
Enter a number from the menu options: 3

Record Sale
Enter SKU: 004
Enter quantity sold: 6

Starting Quantity: 55
Quantity Sold: 6
Remaining Quantity: 49

Sales Receipt
Plate x 6 @ $5.00 = $30.00


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Save Data
7. Load Data
8. Quit
Enter a number from the menu options: 8
Program Closed

Process finished with exit code 0


Week 7
------------------------------------------------------------------------------------------------------------------------
Progress: Normalized all entries for SKUs by adding .strip().upper(). Added find product by name to the menu options. The name search includes partial, case insensitive product name searches, so entering "tea" will find "teapot". This is shown below.

INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Save Data
8. Load Data
9. Quit
Enter a number from the menu options: 6

Find Product By Name
Enter Product Name: tea
Name: Teapot
SKU: 003
Category: Kitchenware
Price: $25.00
Quantity: 30


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Save Data
8. Load Data
9. Quit
Enter a number from the menu options: 9
Program Closed

Process finished with exit code 0


Week 8
------------------------------------------------------------------------------------------------------------------------
Progress: Converted inventory storage from a list structure to a dictionary keyed by SKU. Added sales history storage using a list of transaction objects. Implemented update product functionality and created inventory, low stock, and sales history reports. Tested reports with multiple sample products and sales.

Acceptance Check: Successfully searched, updated, and reported on five products and three recorded sales.

Results:

INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 5

Find Product By SKU
Enter SKU: 001
Name: Mug
SKU: 001
Category: Kitchenware
Price: $8.50
Quantity: 100


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 5

Find Product By SKU
Enter SKU: 002
Name: Bowl
SKU: 002
Category: Kitchenware
Price: $6.50
Quantity: 85


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 5

Find Product By SKU
Enter SKU: 003
Name: Teapot
SKU: 003
Category: Kitchenware
Price: $25.00
Quantity: 30


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 6

Find Product By Name
Enter Product Name: m
Name: Mug
SKU: 001
Category: Kitchenware
Price: $8.50
Quantity: 100


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 6

Find Product By Name
Enter Product Name: tea
Name: Teapot
SKU: 003
Category: Kitchenware
Price: $25.00
Quantity: 30


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 3

Record Sale
Enter SKU: 001
Enter quantity sold: 5

Starting Quantity: 100
Quantity Sold: 5
Remaining Quantity: 95

Sales Receipt
Mug x 5 @ $8.50 = $42.50


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 3

Record Sale
Enter SKU: 004
Enter quantity sold: 10

Starting Quantity: 50
Quantity Sold: 10
Remaining Quantity: 40

Sales Receipt
Plate x 10 @ $5.00 = $50.00


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 3

Record Sale
Enter SKU: 002
Enter quantity sold: 3

Starting Quantity: 85
Quantity Sold: 3
Remaining Quantity: 82

Sales Receipt
Bowl x 3 @ $6.50 = $19.50


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 1

Inventory Report
Name: Mug, SKU: 001, Category: Kitchenware, Price: $8.50, Quantity: 95
Name: Bowl, SKU: 002, Category: Kitchenware, Price: $6.50, Quantity: 82
Name: Teapot, SKU: 003, Category: Kitchenware, Price: $25.00, Quantity: 30
Name: Plate, SKU: 004, Category: Kitchenware, Price: $5.00, Quantity: 40


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 8

Low Stock Report
No low stock products.


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 12

Sales History
SKU: 001, Product: Mug, Quantity: 5, Subtotal: $42.50
SKU: 004, Product: Plate, Quantity: 10, Subtotal: $50.00
SKU: 002, Product: Bowl, Quantity: 3, Subtotal: $19.50


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 7

Update Product
Enter SKU: 001
Name (Mug): Big Mug
Category (Kitchenware): Kitchenware
Price (8.5): 8.5
Product updated.


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 12

Sales History
SKU: 001, Product: Mug, Quantity: 5, Subtotal: $42.50
SKU: 004, Product: Plate, Quantity: 10, Subtotal: $50.00
SKU: 002, Product: Bowl, Quantity: 3, Subtotal: $19.50


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 16
Program Closed

Process finished with exit code 0

Week 9
------------------------------------------------------------------------------------------------------------------------
Progress: Created a Product class to store SKU, name, category, price, quantity, low-stock threshold, and active status. Added methods to restock inventory, record sales, check low stock status, and convert product information into a dictionary for JSON storage.

Product
--------------------------------
sku
name
category
price
quantity
low_stock
active
--------------------------------
restock()
sell()
is_low_stock()
to_dict()

Acceptance check results:

Test 1: invalid quantity sale
Expected: error message
Actual: Sale amount must be greater than 0

Test 2: low stock
Expected: True
Actual: True

Process finished with exit code 0

Week 10
------------------------------------------------------------------------------------------------------------------------
Progress: Added exception handling using ValueError for invalid user input, missing values, duplicate SKUs, invalid quantities, and oversell attempts. Verified that rejected sales do not affect inventory quantities or sales history.

Acceptance check results:

Test 1: valid sale
Expected: 6
Actual: 6

Test 2: invalid sale
Expected: error message
Actual: Sale amount must be greater than 0

Test 3: oversell attempt
Expected: error message
Actual: Not enough inventory available
Quantity Remains: 10

Test 4: low stock
Expected: True
Actual: True

Test 5: not low stock
Expected: False
Actual: False

Test 6: valid restock
Expected: 15
Actual: 15

Test 7: invalid restock
Expected: error message
Actual: Restock amount must be greater than 0

Process finished with exit code 0


Week 11
------------------------------------------------------------------------------------------------------------------------
Progress: Split the main program functions into models.py, inventory.py, reports.py, storage.py.

Contents of each program:

main.py: user menu

models.py: Product, Transaction, Sale, and Restock classes

inventory.py: validating products, validating SKUs, adding a product, recording a sale, restocking, finding products, and updating products

reports.py: inventory, sales history, low stock, restock history, revenue, recursive units sold, and best seller reports

storage.py: save and load 

Checkpoint: All programs ran correctly after splitting.

Week 12
------------------------------------------------------------------------------------------------------------------------
Progress: Added JSON persistence.

Implemented save and load.

Added a new product "Plate", then saved, closed, and restarted. Expect product to remain in inventory.
After restarting the json file reads: 
{
    "001": {
        "sku": "001",
        "name": "Mug",
        "category": "Kitchenware",
        "price": 8.5,
        "quantity": 100,
        "low_stock": 5,
        "active": true
    },
    "002": {
        "sku": "002",
        "name": "Bowl",
        "category": "Kitchenware",
        "price": 6.5,
        "quantity": 85,
        "low_stock": 10,
        "active": true
    },
    "003": {
        "sku": "003",
        "name": "Teapot",
        "category": "Kitchenware",
        "price": 25.0,
        "quantity": 30,
        "low_stock": 5,
        "active": true
    },
    "004": {
        "sku": "004",
        "name": "Plate",
        "category": "Kitchenware",
        "price": 5.0,
        "quantity": 50,
        "low_stock": 5,
        "active": true
    }
}
Test was successful, expected result matched actual result.

Week 13
------------------------------------------------------------------------------------------------------------------------
Progress: Implemented inheritance using a Transaction base class and Sale and Restock subclasses.

Acceptance Check: One Sale and one restock.

INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 3

Record Sale
Enter SKU: 002
Enter quantity sold: 5

Starting Quantity: 85
Quantity Sold: 5
Remaining Quantity: 80

Sales Receipt
Bowl x 5 @ $6.50 = $32.50


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 4

Restock Inventory
Enter SKU: 002
Enter restock amount: 6
Starting Quantity: 80
Restocked: 6
New Quantity: 86


INVENTORY SALES TRACKER
1. Inventory Report
2. Add Product
3. Record Sale
4. Restock Inventory
5. Find Product by SKU
6. Find Product by Name
7. Update Product
8. Low Stock Report
9. Restock History Report
10. Total Revenue Report
11. Recursive Units Sold
12. Sales History
13. Best seller
14. Save Data
15. Load Data
16. Quit
Enter a number from the menu options: 16
Program Closed

Process finished with exit code 0

Sale and restock successfully use the transaction class.

Week 14
------------------------------------------------------------------------------------------------------------------------
Progress: Added a recursive helper function that totals units sold from the sales history list.

Tested: Invalid sale quantities, oversell attempts, invalid restock quantities, malformed JSON data, and blank product information
    
Acceptance check: Verify that the recursive total matches the total produced by the standard report.

Expected Result:
Recursive total matches standard sales total.

Actual Result:
Recursive and standard totals matched.

Week 15
------------------------------------------------------------------------------------------------------------------------
Progress: Added reporting features:

Inventory Report
Sales History Report
Low Stock Report
Total Revenue Report
Best Seller Report
Recursive Units Sold Report

Created best seller tie: if two products tie in sales, the first one listed wins.

Final tests:

Test 1: valid sale
Expected: 6
Actual: 6

Test 2: invalid sale
Expected: error message
Actual: Sale amount must be greater than 0

Test 3: product dictionary
Expected SKU: 001
Actual: 001

Test 4: sale object
Expected Quantity: 2
Actual: 2

Test 5: oversell attempt
Expected: error message
Actual: Not enough inventory available
Quantity Remains: 10

Test 6: low stock
Expected: True
Actual: True

Test 7: not low stock
Expected: False
Actual: False

Test 8: valid restock
Expected: 15
Actual: 15

Test 9: invalid restock
Expected: error message
Actual: Restock amount must be greater than 0

Test 10: sale of entire inventory
Expected Quantity: 0
Actual: 0

Test 11: dictionary stores product information
Expected Category: Kitchenware
Actual: Kitchenware
Expected Price: 6.5
Actual: 6.5

Test 12: oversell does not change quantity
Expected Quantity: 35
Actual: 35

Process finished with exit code 0


Week 16
------------------------------------------------------------------------------------------------------------------------
Progress: Imported all python files into GitHub with the same organization. Verified that all menu options worked properly.

I can confirm that no real data is present, only for testing purposes.

Final features demonstrated:
1) inventory report
2) add product
3) record sale
4) restock inventory
5) find product by SKU
6) find product by name
7) update product
8) low stock report
9) restock history report
10) total revenue report
11) recursive units sold
12) sales history
13) best seller data
14) save data
15) load data
16) quit program

