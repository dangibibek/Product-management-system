
PRODUCT_FILE = "products.txt"

def save_products(products):
    try:
        with open(PRODUCT_FILE, "w") as f:
            for p in products:
                line = p['name'] + ", " + p['brand'] + ", " + str(p['qty']) + ", " + "%.2f" % p['cost'] + ", " + p['origin'] + "\n"
                f.write(line)
        print("Saved", len(products), "products to", PRODUCT_FILE + ".")
    except Exception as e:
        print("Error saving products:", e)
        raise

def write_invoice(filename, lines):
    try:
        with open(filename, "w") as inv:
            inv.write("\n".join(lines))
        print("Invoice", "'" + filename + "'", "created successfully.")
    except Exception as e:
        print("Error writing invoice", "'" + filename + "':", e)
        raise


