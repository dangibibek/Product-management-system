from read import load_products  # Import the function to load products
from operations import process_sale, process_restock  # Import sale and restock functions

def display_products(products):
    # Display product table
    headers = ["#", "Name", "Brand", "Qty", "Cost", "Origin"]
    widths = [4, 20, 15, 8, 12, 15]
    sep = "+" + "+".join("-" * w for w in widths) + "+"

    print(sep)
    
    # Header row
    header_row = "|"
    for i in range(len(headers)):
        h = headers[i]
        w = widths[i]
        header_row += " " + h + " " * (w - len(h) - 1) + "|"
    print(header_row)
    print(sep)

    # Product rows
    for i in range(len(products)):
        p = products[i]
        row = "|"
        values = [
            str(i + 1),
            p['name'],
            p['brand'],
            str(p['qty']),
            "Rs. " + str(round(p['cost'], 2)),
            p['origin']
        ]
        for j in range(len(values)):
            val = values[j]
            w = widths[j]
            row += " " + val + " " * (w - len(val) - 1) + "|"
        print(row)
        print(sep)

def display_menu():
    # Show menu options
    print("")
    print("Menu:")
    print(" 1. Sale")
    print(" 2. Restock")
    print(" 3. Exit")

def main():
     # Display welcome message before anything else
    print("-------- Welcome to WeCare Skincare Shop --------\n")


    try:
        products = load_products()  # Load products from file
    except Exception:
        return  # If loading fails, exit

    while True:
        display_products(products)  # Show current inventory
        display_menu()  # Show menu
        choice = input("Select option (1-3): ")
        choice = choice.replace("\n", "").replace("\r", "")  # Remove newline chars

        if choice == "1":
            process_sale(products)  # Run sale process
        elif choice == "2":
            process_restock(products)  # Run restock process
        elif choice == "3":
            print("Goodbye!")  # Exit
            break
        else:
            print("Invalid choice; please select 1, 2, or 3.")  # Invalid input

if __name__ == "__main__":
    main()
