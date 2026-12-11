# Lab 05: Object-Oriented Shopping Cart
# Classes, objects, lists, tuples, conditions and recursion.

# Task 1: Define a product.
class Product:
    def __init__(self, name, price, stock):
        # Each object stores its own instance variables.
        self.name = name
        self.price = price
        self.stock = stock

    def __str__(self):
        # print(product) automatically calls this method.
        return f"{self.name}: ${self.price:.2f}, Stock: {self.stock}"


# Task 2: Define the shopping cart.
class ShoppingCart:
    def __init__(self):
        # Each entry is a tuple: (Product object, quantity).
        self.cart = []

    def add_item(self, product, quantity):
        # Validate using conditions, not exceptions.
        if quantity <= 0:
            print("Quantity must be positive.")
            return
        if product.stock >= quantity:
            self.cart.append((product, quantity))
            product.stock -= quantity
            print(f"Added {quantity} {product.name}(s) to the cart.")
        else:
            print(f"Only {product.stock} {product.name}(s) available.")

    def remove_item(self, product):
        for item in self.cart:
            # item[0] is the product; item[1] is the quantity.
            if item[0] == product:
                self.cart.remove(item)
                product.stock += item[1]
                print(f"Removed {product.name} from the cart.")
                # Remove only the first matching entry, as in the lab.
                return
        print(f"{product.name} is not in the cart.")

    def __str__(self):
        if not self.cart:
            return "Your cart is empty."
        result = "Your Cart:\n"
        # Unpack each tuple into two variables.
        for product, quantity in self.cart:
            subtotal = product.price * quantity
            result += f"{product.name}: {quantity} x ${product.price:.2f} = ${subtotal:.2f}\n"
        return result

    # Task 3: Calculate the total recursively.
    def calculate_total(self, index=0):
        # Base case: no more entries to process.
        if index == len(self.cart):
            return 0
        product, quantity = self.cart[index]
        subtotal = product.price * quantity
        # Recursive case: process the next entry.
        return subtotal + self.calculate_total(index + 1)


# Task 4: Manage the product catalog.
class ProductCatalog:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def search_product(self, name, index=0):
        # Base case: product was not found.
        if index == len(self.products):
            return None
        product = self.products[index]
        if product.name == name:
            return product
        # Recursive case: search the next product.
        return self.search_product(name, index + 1)

    def display_catalog(self):
        print("\n--- Product Catalog ---")
        for product in self.products:
            print(product)


# Task 5: Create objects and interact with the shopping cart.
def main():
    catalog = ProductCatalog()
    catalog.add_product(Product("apple", 1.50, 100))
    catalog.add_product(Product("banana", 0.75, 150))
    catalog.add_product(Product("milk", 2.00, 50))
    catalog.add_product(Product("bread", 2.50, 80))
    catalog.add_product(Product("eggs", 3.00, 60))
    cart = ShoppingCart()
    catalog.display_catalog()

    while True:
        action = input("\nEnter 'catalog', 'add', 'remove', 'view', or 'done': ").strip().lower()
        if action == "done":
            print("Thank you for shopping!")
            break
        elif action == "catalog":
            catalog.display_catalog()
        elif action == "add":
            name = input("Enter product name: ").strip().lower()
            product = catalog.search_product(name)
            if product is not None:
                quantity = input("Enter quantity: ").strip()
                # Check that the text contains decimal digits before int().
                if quantity.isdecimal() and len(quantity) <= 9:
                    cart.add_item(product, int(quantity))
                else:
                    print("Enter a positive whole number (up to 9 digits).")
            else:
                print("Product not found.")
        elif action == "remove":
            name = input("Enter product name to remove: ").strip().lower()
            product = catalog.search_product(name)
            if product is not None:
                cart.remove_item(product)
            else:
                print("Product not found.")
        elif action == "view":
            print(cart)
            print(f"Total Cost: ${cart.calculate_total():.2f}")
        else:
            print("Invalid option. Please try again.")


# Run the program only when this file is executed directly.
if __name__ == "__main__":
    main()
