import time  # for timestamp and date
import re    # for validating names and contacts
from math import floor  # for "buy 3 get 1 free" logic
from read import load_products  # import loader
from write import save_products, write_invoice  # import savers

def timestamp():
    return time.strftime("%Y%m%d_%H%M%S")

def calculate_free_units(qty):
    return floor(qty / 3)

def process_sale(products): # handles a customer purchase
    while True:    #infinite loop
        customer = input("Customer name: ")
        customer = customer.replace("\n", "").replace("\r", "") # Removes any newline or carriage return characters (in case they are accidentally added).
        if re.match(r'^[A-Za-z ]+$', customer): # it validates the customer's name and makes sure that the customer's name only conatin letters and spaces
            break
        print("Invalid name. Use letters and spaces only.")

    while True:
        contact = input("Customer contact (7-15 digits): ")
        contact = contact.replace("\n", "").replace("\r", "")
        if re.match(r'^\d{7,15}$', contact):
            break
        print("Invalid contact. Enter 7-15 digits.")

    print("\nEnter product numbers to purchase; blank to finish.")
    basket = [] # select multiple products they want to purchase and store them in a list called basket.
    while True:
        idx = input("Product # (or Enter to finish): ")
        idx = idx.replace("\n", "").replace("\r", "")
        if not idx: # If the user just presses Enter without typing anything, the loop breaks.


            break
        try:
            i = int(idx) - 1
            qty = int(input(" Quantity to buy: "))
            prod = products[i]
            if qty <= 0 or qty > prod['qty']: # If invalid, it prints an error message and skips back to the start of the loop using continue.
                print("Invalid quantity. Available: " + str(prod['qty']))
                continue
            basket.append((i, qty)) # If all is valid, appends a tuple (i, qty) to the basket.
        except (ValueError, IndexError):
            print("Invalid selection; please try again.")

    if not basket:
        print("No items selected.")
        return # Exits the process_sale function early using return


  # generating invoice and updating the product stock after the customer has chosen what to buy.
    ts = timestamp()
    filename = "sale_" + ts + ".txt"  # Creates a filename like sale_20250512_153000.txt
    date_str = time.asctime()

    headers = ["Item", "Brand", "Bought", "Free", "UnitPrice", "Subtotal"]  # column titles for invoice
    widths = [20, 15, 8, 6, 12, 12]
    sep = "+" + "+".join("-"*w for w in widths) + "+"  # yesle seperator line banauxa

    lines = [sep,
            ("| SALE INVOICE " + ts + " |").center(sum(widths)+len(widths)-1),
            sep,
            ("| Customer: " + customer + " | Contact: " + contact + " |").ljust(sum(widths)+len(widths)-1)+"|",
            sep,
            "|" + "|".join(" " + h.ljust(w-1) for h,w in zip(headers,widths)) + "|", 
            sep]     # Starts building a list of text lines to write to the invoice file.


    total_amount = 0.0   

    for i, qty in basket:   # Loop over each (product index, quantity) tuple in the shopping basket.
        prod = products[i]
        free = calculate_free_units(qty)
        unit_price = prod['cost'] * 2
        subtotal = qty * unit_price
        prod['qty'] -= (qty + free) # Reduces the product's stock by the number of paid + free items.
        total_amount += subtotal #total_amount = total_amount + subtotal

 # Add item to the invoice     
        row = [prod['name'], prod['brand'], str(qty), str(free), "Rs. " + "%.2f" % unit_price, "Rs. " + "%.2f" % subtotal] 
        lines.append("|" + "|".join(" " + c.ljust(w-1) for c,w in zip(row,widths)) + "|")
        lines.append(sep)

    total_line = " TOTAL AMOUNT: Rs. " + "%.2f" % total_amount + " "
    lines.append("|" + total_line.center(sum(widths)+len(widths)-1) + "|") #Formats and appends the row to the invoice
    lines.append(sep)

    write_invoice(filename, lines)
    save_products(products)  # Saves the updated products list (with reduced stock) back to storage.

    for ln in lines:
        print(ln)
    print("Sale complete. Invoice saved: " + filename + "\n")

def process_restock(products):
    while True:
        supplier = input("Supplier name: ")
        supplier = supplier.replace("\n", "").replace("\r", "")
        if re.match(r'^[A-Za-z ]+$', supplier):
            break
        print("Invalid name. Use letters and spaces only.")

    print("\nEnter product numbers to restock; blank to finish.")
    restocks = []  # Initializes an empty list restocks to store restock details.
    while True:
        idx = input("Product # (or Enter to finish): ")
        idx = idx.replace("\n", "").replace("\r", "")
        if not idx:
            break    # If blank (user hits Enter), it ends the loop.
        try:
            i = int(idx) - 1
            qty = int(input(" Quantity to add: "))
            prod = products[i]
            if qty <= 0:
                print("Quantity must be positive.")
                continue
              
            cost_in = input(" New cost (Enter to keep Rs. " + "%.2f" % prod['cost'] + "): ")
            cost_in = cost_in.replace("\n", "").replace("\r", "")  # If left blank, the cost remains unchanged
            new_cost = float(cost_in) if cost_in else prod['cost'] # Converts to float if a new value is entered.
            restocks.append((i, qty, new_cost)) # Appends a tuple of product index, quantity, and new cost to the restocks list.
        except (ValueError, IndexError):
            print("Invalid selection; please try again.")

    if not restocks:
        print("No items selected.")
        return
# invoice for restock
    ts = timestamp()
    filename = "restock_" + ts + ".txt"
    date_str = time.asctime()

    headers = ["Item", "Brand", "Added", "UnitCost", "Subtotal"]
    widths = [20, 15, 8, 12, 12]
    sep = "+" + "+".join("-"*w for w in widths) + "+"

    lines = [sep,
            ("| RESTOCK INVOICE " + ts + " |").center(sum(widths)+len(widths)-1),
            sep,
            ("| Supplier: " + supplier + " |").ljust(sum(widths)+len(widths)-1)+"|",
            sep,
            "|" + "|".join(" " + h.ljust(w-1) for h,w in zip(headers,widths)) + "|",
            sep]
    total_cost = 0.0

    for i, qty, cost in restocks:
        prod = products[i]
        prod['qty'] += qty
        prod['cost'] = cost
        subtotal = qty * cost
        total_cost += subtotal

        row = [prod['name'], prod['brand'], str(qty), "Rs. " + "%.2f" % cost, "Rs. " + "%.2f" % subtotal]  # Formats each row and appends it to the invoice.
        lines.append("|" + "|".join(" " + c.ljust(w-1) for c,w in zip(row,widths)) + "|")
        lines.append(sep)

    total_line = " TOTAL COST: Rs. " + "%.2f" % total_cost + " "   # Formats and appends the total cost at the bottom of the invoice
    lines.append("|" + total_line.center(sum(widths)+len(widths)-1) + "|")
    lines.append(sep)

    write_invoice(filename, lines)
    save_products(products)  #Saves the updated product list with new stock and costs.

    for ln in lines:
        print(ln)
    print("Restock complete. Invoice saved: " + filename + "\n")
