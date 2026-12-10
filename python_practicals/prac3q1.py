# Q1. Movie Ticket Booking System (Easy – 5 Marks)
# Create a Python program for a movie ticket booking system.
# 1. Accept the following details from the user:
# o Customer Name
# o Number of Tickets
# o Ticket Price
# 2. Calculate and display the total ticket cost.
# 3. Handle the following errors using exception handling:
#   Customer name should not be empty.
#   Number of tickets should be greater than 0.
#   Ticket price should be greater than 0.
#   Invalid input type.

try:
    name = input("Enter customer name: ")
    if name== "":
        raise Exception("Customer name should not be empty.")

    tickets = int(input("Enter number of tickets: "))
    if tickets <= 0:
        raise Exception("Number of tickets should be greater than 0.")

    price = float(input("Enter ticket price: "))
    if price <= 0:
        raise Exception("Ticket price should be greater than 0.")

    total = tickets * price
    print("Customer Name:", name)
    print("Total Cost:", total)

except ValueError:
    print("Error: Invalid input type.")
except Exception as e:
    print("Error!", e)