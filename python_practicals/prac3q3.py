# Q3. Online Shopping Order Management System (Difficult – 8 Marks)
# Create a Python program for an online shopping order system.
# 1. Create a class named Order with:
# o Order ID
# o Product Name
# o Quantity
# o Available Stock
# 2. Create the following methods:
# o place_order()
# o update_stock()
# o display_order()
# 3. Handle the following exceptions:
# o Invalid Order ID
# o Quantity less than or equal to zero
# o Ordered quantity greater than available stock
# 4. Create two threads:
# o Order Processing Thread
# o Stock Update Thread
# 5. Display the updated stock after order processing.

# Q3. Online Shopping Order Management System
import threading

class Order:
    def __init__(self, order_id, product, quantity, stock):
        if not order_id.isdigit():
            raise Exception("Invalid Order ID.")
        self.order_id = order_id
        self.product = product
        self.quantity = quantity
        self.stock = stock

    def place_order(self):
        if self.quantity <= 0:
            print("Error: Quantity should be greater than zero.")
        elif self.quantity > self.stock:
            print("Error: Ordered quantity is greater than available stock.")
        else:
            print("Order placed successfully.")
            self.update_stock()

    def update_stock(self):
        self.stock = self.stock - self.quantity

    def display_order(self):
        print("Order ID:", self.order_id)
        print("Product:", self.product)
        print("Quantity:", self.quantity)
        print("Updated Stock:", self.stock)

try:
    oid = input("Enter Order ID: ")
    product = input("Enter Product Name: ")
    qty = int(input("Enter Quantity: "))
    stock = int(input("Enter Available Stock: "))

    o = Order(oid, product, qty, stock)

    t1 = threading.Thread(target=o.place_order)      # Order Processing Thread
    t2 = threading.Thread(target=o.display_order)    # Stock Update / Display Thread

    t1.start()
    t1.join()
    t2.start()
    t2.join()

except ValueError:
    print("Error: Invalid input type.")
except Exception as e:
    print("Error:", e)