# Lab 06: Exception Handling in the Shopping Cart System
# Standalone continuation of Lab 05, with no inheritance or super().
# Original custom exception tasks are adapted to built-in exceptions.
# The three classes retain their original object-oriented structure.

class Product:
    def __init__(self, name, price, stock):
        # Each object stores its own instance variables.
        self.name = name
        self.price = price
        self.stock = stock

    def __str__(self):
        # print(product) automatically calls this method.
        return f"{self.name}: ${self.price:.2f}, Stock: {self.stock}"

    # Task 5: Safeguard stock updates using built-in exceptions.
    def update_stock(self, quantity):
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")
        if self.stock < quantity:
            raise ValueError(f"Insufficient stock for {self.name}.")
        self.stock -= quantity


# Task 2: Define the shopping cart.
class ShoppingCart:
    def __init__(self):
        # Each entry is a tuple: (Product object, quantity).
        self.cart = []

    def add_item(self, product, quantity):
        # If update_stock raises an exception, append is not executed.
        product.update_stock(quantity)
        self.cart.append((product, quantity))
        print(f"Added {quantity} {product.name}(s) to the cart.")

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


# Task 6: Handle missing products using a built-in exception.
def search_product(catalog, product_name):
    product = catalog.search_product(product_name)
    if product is None:
        # Let the calling function handle the exception.
        raise ValueError(f"Product '{product_name}' not found.")
    return product


# Task 1: Validate product selection and quantity.
def add_item_to_cart(cart, catalog, product_name, quantity):
    try:
        product = search_product(catalog, product_name)
        # update_stock() validates the quantity and available stock.
        cart.add_item(product, quantity)
    except ValueError as e:
        # e is the exception object; printing it shows its message.
        print(f"Error: {e}")


# Task 2: Validate discount percentages.
def calculate_discounted_price(product, discount_percentage):
    # Zero percent is valid. The denominator is always 100.
    # The chained comparison also rejects NaN (not a number).
    if not 0 <= discount_percentage <= 100:
        raise ValueError("Discount must be between 0 and 100.")
    return product.price * (1 - discount_percentage / 100)


# Task 2 extension: Demonstrate a genuine ZeroDivisionError.
def calculate_average_price(cart):
    try:
        total_quantity = 0
        for product, quantity in cart.cart:
            total_quantity += quantity
        # An empty cart has zero items, causing division by zero.
        return cart.calculate_total() / total_quantity
    except ZeroDivisionError:
        print("Cannot calculate the average of an empty cart.")
        return None


# Task 3: Repeat until a valid menu choice is entered.
def get_menu_selection():
    while True:
        try:
            # int() automatically raises ValueError for invalid text.
            choice = int(input("Enter your choice: "))
            if choice not in range(1, 7):
                # raise generates an exception manually.
                raise ValueError("Choice must be between 1 and 6.")
            return choice
        except ValueError as e:
            print(f"Error: {e}. Please try again.")


# Task 4 adaptation: Instead of defining a custom exception class,
# Product.update_stock() raises ValueError when stock is insufficient.
# This demonstrates exception propagation without inheritance.


# Putting it all together.
def main():
    catalog = ProductCatalog()
    catalog.add_product(Product("apple", 1.50, 100))
    catalog.add_product(Product("banana", 0.75, 150))
    catalog.add_product(Product("milk", 2.00, 50))
    catalog.add_product(Product("bread", 2.50, 80))
    catalog.add_product(Product("eggs", 3.00, 60))
    cart = ShoppingCart()

    while True:
        print("\n--- Shopping Cart Menu ---")
        print("1. View Product Catalog")
        print("2. Add Item to Cart")
        print("3. Remove Item from Cart")
        print("4. View Cart and Total")
        print("5. Apply Discounts")
        print("6. Exit")

        try:
            choice = get_menu_selection()
            if choice == 1:
                catalog.display_catalog()
            elif choice == 2:
                name = input("Enter product name to add: ").strip().lower()
                # Invalid integer input is caught by main().
                quantity = int(input("Enter quantity: "))
                add_item_to_cart(cart, catalog, name, quantity)
            elif choice == 3:
                name = input("Enter product name to remove: ").strip().lower()
                product = search_product(catalog, name)
                cart.remove_item(product)
            elif choice == 4:
                print(cart)
                print(f"Total Cost: ${cart.calculate_total():.2f}")
                average = calculate_average_price(cart)
                if average is not None:
                    print(f"Average Item Price: ${average:.2f}")
            elif choice == 5:
                discount = float(input("Enter discount percentage: "))
                # Validate once, even when the cart is empty.
                if not 0 <= discount <= 100:
                    raise ValueError("Discount must be between 0 and 100.")
                discounted_total = 0
                for product, quantity in cart.cart:
                    price = calculate_discounted_price(product, discount)
                    discounted_total += price * quantity
                    print(f"{product.name}: Discounted Price = ${price:.2f}")
                # Display the discount without changing original prices.
                print(f"Discounted Total: ${discounted_total:.2f}")
            elif choice == 6:
                print("Exiting the program. Thank you!")
                break
        except ValueError as e:
            # Handles invalid numerical input and validation failures.
            print(f"Input Error: {e}")
        except Exception as e:
            # General handler comes after the specific handler.
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
