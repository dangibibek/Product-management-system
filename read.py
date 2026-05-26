PRODUCT_FILE = "products.txt"

def clean(text):
    while text.startswith(" "): text = text[1:]
    while text.endswith(" "): text = text[:-1]
    return text.replace("\n", "").replace("\r", "")

def load_products():
    products = []
    try:
        with open(PRODUCT_FILE, "r") as f:
            for line in f:
                line = clean(line)
                if line == "":
                    continue
                parts = line.split(",")
                if len(parts) != 5:
                    continue
                name = clean(parts[0])
                brand = clean(parts[1])
                qty = int(clean(parts[2]))
                cost = float(clean(parts[3]))
                origin = clean(parts[4])
                products.append({
                    "name": name,
                    "brand": brand,
                    "qty": qty,
                    "cost": cost,
                    "origin": origin
                })
        print("Loaded " + str(len(products)) + " products from " + PRODUCT_FILE + ".")
    except FileNotFoundError:
        print("Error: '" + PRODUCT_FILE + "' not found.")
        raise
    except Exception as e:
        print("Error reading products: " + str(e))
        raise
    return products
