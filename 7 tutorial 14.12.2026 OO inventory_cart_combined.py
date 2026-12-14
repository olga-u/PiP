import json


class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def __str__(self):
        return f"{self.name}: ${self.price}, Stock: {self.stock}"


class ShoppingCart:
    def __init__(self):
        self.cart = []

    def add_item(self, product, quantity):
        if product.stock >= quantity:
            self.cart.append((product, quantity))
            product.stock -= quantity
            print(f"Added {quantity} {product.name}(s) to the cart.")
        else:
            print(f"Only {product.stock} {product.name}(s) available.")

    def remove_item(self, product):
        for item in self.cart:
            if item[0] == product:
                self.cart.remove(item)
                product.stock += item[1]
                print(f"Removed {product.name} from the cart.")
                return
        print(f"{product.name} is not in the cart.")

    def calculate_total(self):
        total = 0
        for product, quantity in self.cart:
            total += product.price * quantity
        return total

    def __str__(self):
        if not self.cart:
            return "Your cart is empty."

        result = "Your Cart:\n"
        for product, quantity in self.cart:
            result += (
                f"{product.name}: {quantity} x ${product.price} "
                f"= ${product.price * quantity}\n"
            )
        return result


class ProductCatalog:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def search_product(self, name):
        for product in self.products:
            if product.name == name:
                return product
        return None


def load_catalog_from_file(filename):
    catalog = ProductCatalog()
    try:
        with open(filename, "r") as file:
            for line in file:
                name, price, stock = line.strip().split(",")
                catalog.add_product(Product(name, float(price), int(stock)))
        print("Catalog loaded successfully!")
    except FileNotFoundError:
        print(f"Error: {filename} not found.")
    return catalog


def save_cart_to_file(cart, filename):
    try:
        with open(filename, "w") as file:
            for product, quantity in cart.cart:
                file.write(f"{product.name}, {quantity}, {product.price}\n")
        print(f"Cart saved to {filename}.")
    except IOError as e:
        print(f"Error writing to file: {e}")


def save_cart_state(cart, filename):
    try:
        data = [
            {"name": product.name, "quantity": quantity, "price": product.price}
            for product, quantity in cart.cart
        ]
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)
        print(f"Cart state saved to {filename}.")
    except IOError as e:
        print(f"Error writing to file: {e}")


def load_cart_state(catalog, filename):
    try:
        with open(filename, "r") as file:
            data = json.load(file)
            cart = ShoppingCart()
            for item in data:
                product = catalog.search_product(item["name"])
                if product:
                    cart.add_item(product, item["quantity"])
            print("Cart state restored!")
            return cart
    except FileNotFoundError:
        return ShoppingCart()


def main():
    catalog_file = "catalog.txt"
    cart_file = "cart.json"

    catalog = load_catalog_from_file(catalog_file)
    cart = load_cart_state(catalog, cart_file)

    while True:
        print("\n--- Shopping Cart Menu ---")
        print("1. View Product Catalog")
        print("2. Add Item to Cart")
        print("3. Remove Item from Cart")
        print("4. View Cart and Total")
        print("5. Save Cart (Text Export)")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            for product in catalog.products:
                print(product)

        elif choice == "2":
            product_name = input("Enter product name to add: ")
            product = catalog.search_product(product_name)
            if product:
                try:
                    quantity = int(input(f"Enter quantity for {product.name}: "))
                    cart.add_item(product, quantity)
                    save_cart_state(cart, cart_file)
                except ValueError:
                    print("Error: Quantity must be a number.")
            else:
                print("Product not found.")

        elif choice == "3":
            product_name = input("Enter product name to remove: ")
            product = catalog.search_product(product_name)
            if product:
                cart.remove_item(product)
                save_cart_state(cart, cart_file)
            else:
                print("Product not found.")

        elif choice == "4":
            print(cart)
            print(f"Total Cost: ${cart.calculate_total():.2f}")

        elif choice == "5":
            save_cart_to_file(cart, "cart.txt")

        elif choice == "6":
            print("Exiting. Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()


class Product:

    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def __str__(self):
        return f"{self.name}: ${self.price:.2f}, Stock: {self.stock}"


# Empty list for storing reconstructed objects
products = []

# Open the external file in reading mode
with open("products.txt", "r") as file:

    # Read one line at a time
    for line in file:

        # Remove whitespace and split the attributes
        name, price, stock = line.strip().split(",")

        # Reconstruct a Product object
        product = Product(name, float(price), int(stock))

        # Add the object to the list
        products.append(product)


# Display all reconstructed objects
for product in products:
    print(product)