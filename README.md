Inventory-sales-tracker
------------------------------------------------------------------------------------------------------------------------
Emily Wishart
Semester Project: Small Store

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
/Users/emilywishart/PycharmProjects/WelcomeScreen/.venv/bin/python /Users/emilywishart/PycharmProjects/WelcomeScreen/sem_project.py 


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


Week 9
------------------------------------------------------------------------------------------------------------------------
Progress: Created a Product class to manage inventory data. Added methods for restocking inventory, recording sales, checking low stock status, and converting product information into dictionary format for storage. Implemented Transaction, Sale, and Restock classes using inheritance.


Week 10
------------------------------------------------------------------------------------------------------------------------
Progress: Added exception handling using ValueError for invalid user input, missing values, duplicate SKUs, invalid quantities, and oversell attempts. Verified that rejected sales do not affect inventory quantities or sales history.


Week 11
------------------------------------------------------------------------------------------------------------------------
Progress: Organized the application into separate modules.


Week 12
------------------------------------------------------------------------------------------------------------------------
Progress: Added JSON persistence.


Week 13
------------------------------------------------------------------------------------------------------------------------
Progress: Implemented inheritance using a Transaction base class and Sale and Restock subclasses.


Week 14
------------------------------------------------------------------------------------------------------------------------
Progress: Added recursion using a helper function that recursively totals units sold from the sales history list.


Week 15
------------------------------------------------------------------------------------------------------------------------
Progress: Added reporting features:

Inventory Report
Sales History Report
Low Stock Report
Total Revenue Report
Best Seller Report
Recursive Units Sold Report


Week 16
------------------------------------------------------------------------------------------------------------------------
