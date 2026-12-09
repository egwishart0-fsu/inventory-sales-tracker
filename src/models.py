#Emily Wishart
#This program defines class Product, Transaction, Sale, and Restock.
class Product:
    def __init__(self,sku,name,category,price,quantity,low_stock=5,active=True):
        self.sku = sku
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity
        self.low_stock = low_stock
        self.active = active

    def restock(self, amount):
        if amount <= 0:
            raise ValueError("Restock amount must be greater than 0")
        self.quantity += amount

    def sell(self, amount):
        if amount <= 0:
            raise ValueError("Sale amount must be greater than 0")
        if amount > self.quantity:
            raise ValueError("Not enough inventory available")

        self.quantity -= amount

    def is_low_stock(self):
        return self.quantity <= self.low_stock

    def to_dict(self):
        return {
            "sku": self.sku,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "quantity": self.quantity,
            "low_stock": self.low_stock,
            "active": self.active
        }
class Transaction:
    def __init__(self,sku,name,quantity):
        self.sku = sku
        self.name = name
        self.quantity = quantity

class Sale(Transaction):
    def __init__(self,sku,name,quantity,price,subtotal):
        super().__init__(sku,name,quantity)
        self.price = price
        self.subtotal = subtotal
        self.type = "Sale"

    def to_dict(self):
        return {
            "sku": self.sku,
            "name": self.name,
            "quantity": self.quantity,
            "price": self.price,
            "subtotal": self.subtotal
        }
class Restock(Transaction):
    def __init__(self,sku,name,quantity):
        super().__init__(sku,name,quantity)
        self.type = "Restock"

    def to_dict(self):
        return {
            "sku": self.sku,
            "name": self.name,
            "quantity": self.quantity
        }
