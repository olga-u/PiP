# 1. Review the list
test = ["2", 3, 4]
print(test)
print(test[0])

# # 2. Review classes and objects

class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock
    # 2.1 print without self

#     # 2.2.print with self
    def __str__(self):
        return f"{self.name}: ${self.price}, Stock: {self.stock}"
        # return f"Product name: {self.name} Price: {self.price} Stock {self.stock} items"
    
print ("/////////////////////////")
p1 = Product("non", 3000, 100)
print (p1) # 2.1 print with and without self
print(p1.name) # 2.1 print with and without self
print(p1.price)
# # 3. Review file operations

def load_catalog_from_file(filename):
    catalog = []

    with open(filename, "r") as file:
        for line in file:
            name, price, stock = line.split(",")
            catalog.append(Product(name, price, stock))
    print("Catalog loaded successfully!")
#     # 3.1 print catalog items inside the function  
    for product in catalog:
        print(product.name)
        
    return catalog

testCatalog = load_catalog_from_file ("catalog.txt")
print(type(testCatalog))
print ("printing catalog", testCatalog)

exampleList = [1,"2", 3]
print("Examplelisst", exampleList)
for p in testCatalog:
    print("Now looping through and printing product: ", p.name)


# p1 = Product ("banana", 1.25, 100)
# 
# testCatalog = [p1, p2, p3]
# # # 3.2 What happens when we print the test?
# # print ("Now printing outside the function ")
# # print (testCatalog) #What is test?
# # # 3.3 What if I want to see each item?
# products1 = [p1 for p in testCatalog]
# print (products1)
# print(products1[0])


# # 3.4 test export and json
import json

def export_catalog_to_json_basic(catalog, filename):
    
    
    products = [p.name for p in catalog]

    with open(filename, "w") as file:
        json.dump(products, file)  # Pass 'file', not 'filename'
    print(f"Catalog exported to {filename}.")


export_catalog_to_json_basic(testCatalog, "basicCatalog.json")

# #3.5 test full export, json and try and except
def export_catalog_to_json(catalog, filename):
    try:
        data = [{"name": p.name, "price": p.price, "stock": p.stock} for p in catalog]
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)
        print(f"Catalog exported to {filename}.")
    except IOError as e:
        print(f"Error writing to file: {e}")

export_catalog_to_json(testCatalog, "fullCatalog.json")

# #3.6 basic json import
# def import_catalog_from_json_basic(filename):
#     with open(filename, "r") as file:
#             data = json.load(file)
#             return [item for item in data]


# basicCatalogue1= import_catalog_from_json_basic("basicCatalog.json")
# print ("Import operations with basicCatalogue ")
# print (basicCatalogue1)

# # 3.7 full json import

def import_catalog_from_json(filename):
    try:
        with open(filename, "r") as file:
            data = json.load(file)
            return [Product(item["name"], item["price"], item["stock"]) for item in data]
    except FileNotFoundError:
        print(f"Error: {filename} not found.")
        return []


# fullCatalogue1= import_catalog_from_json_basic("fullCatalog.json")
# print ("Import operations with fullCatalogue ")
# print (fullCatalogue1)

# # WHY use Product class?
# # When you read a .json file using data = json.load(file), Python produces a list of dictionaries like this:
# # python
# # [
# #     {"name": "Apple", "price": 1.5, "stock": 10},
# #     {"name": "Banana", "price": 0.75, "stock": 20}
# # ]
# # Use code with caution.
# # If you returned data directly without Product(...):
# # • Dot notation would break: Code like p.name or p.stock would crash with AttributeError: 'dict' object has no attribute 'name' (dictionaries require item["name"] instead of item.name).
# # • Custom methods would disappear: Any methods inside your Product class (such as display(), update_stock(), or __str__) wouldn't exist on a plain dictionary.
# # • Inconsistent data types: Functions like export_catalog_to_json(catalog, filename) expect a list of Product objects (p.name, p.price, p.stock). Converting them on import keeps your catalog format consistent across the whole program.


# # 4 cart operations

# import json


# def save_cart(cart, filename):
#     data = []
#     for item in cart:
#         data.append(
#             {"name": item["name"], "quantity": item["quantity"], "price": item["price"]}
#         )

#     file = open(filename, "w")
#     json.dump(data, file, indent=4)
#     file.close()
#     print("Cart saved.")


# def load_cart(filename):
#     try:
#         file = open(filename, "r")
#         data = json.load(file)
#         file.close()
#         print("Cart loaded.")
#         return data
#     except FileNotFoundError:
#         print("File not found. Starting with an empty cart.")
#         return []

# my_cart = [
#     {"name": "Paracetamol", "quantity": 2, "price": 5000},
#     {"name": "Vitamin C", "quantity": 1, "price": 12000},
# ]

# save_cart(my_cart, "cart.json")
# restored_cart = load_cart("cart.json")
# print(restored_cart)


# def save_cart_state(cart, filename):
#     try:
#         data = [{"name": p.name, "quantity": q, "price": p.price} for p, q in cart.cart]
#         with open(filename, "w") as file:
#             json.dump(data, file, indent=4)
#         print(f"Cart state saved to {filename}.")
#     except IOError as e:
#         print(f"Error writing to file: {e}")

# def load_cart_state(filename):
#     try:
#         with open(filename, "r") as file:
#             data = json.load(file)
#             cart = ShoppingCart()
#             for item in data:
#                 product = Product(item["name"], item["price"], 0)  # Stock is irrelevant for cart
#                 cart.add_item(product, item["quantity"])
#             print("Cart state restored!")
#             return cart
#     except FileNotFoundError:
#         print(f"Error: {filename} not found.")
#         return ShoppingCart()


# class ShoppingCart:
#     def __init__(self):
#         self.cart = []

#     def add_item(self, product, quantity):
#         if product.stock >= quantity:
#             self.cart.append((product, quantity))
#             product.stock -= quantity
#             print(f"Added {quantity} {product.name}(s) to the cart.")
#         else:
#             print(f"Only {product.stock} {product.name}(s) available.")

#     def remove_item(self, product):
#         for item in self.cart:
#             if item[0] == product:
#                 self.cart.remove(item)
#                 product.stock += item[1]
#                 print(f"Removed {product.name} from the cart.")
#                 return
#         print(f"{product.name} is not in the cart.")
# # ==========================================
# # USAGE EXAMPLES
# # ==========================================

# # Example 1: Saving a cart to a JSON file
# print("--- Example 1: Saving Cart ---")
# my_cart = ShoppingCart()
# p1 = Product("Paracetamol 500mg", 5000, 100)
# p2 = Product("Ibuprofen 400mg", 14000, 50)

# my_cart.add_item(p1, 2)
# my_cart.add_item(p2, 1)

# save_cart_state(my_cart, "pharmacy_cart.json")


# # Example 2: Loading the saved cart back into a new session
# print("\n--- Example 2: Loading Existing Cart ---")
# restored_cart = load_cart_state("pharmacy_cart.json")
# restored_cart.show_cart()


# # Example 3: Handling a missing file (starts a fresh empty cart)
# print("\n--- Example 3: Loading Missing File ---")
# empty_cart = load_cart_state("non_existent_cart.json")
# empty_cart.show_cart()
