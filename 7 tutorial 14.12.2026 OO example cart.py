class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, product, quantity=1):
        self.items.append((product, quantity))

    def remove_item(self, product_name):
        for i, (product, quantity) in enumerate(self.items):
            if product.name == product_name:
                del self.items[i]
                return True
        return False

    def get_total(self):
        # Calculate the total price by multiplying each product's price by its quantity and summing the results
        return sum(product.price * quantity for product, quantity in self.items)

    def get_total_recursive(self, index=0):
        if index == len(self.items):
            return 0

        product, quantity = self.items[index]
        return product.price * quantity + self.get_total_recursive(index + 1)

    def show_cart(self):
        if not self.items:
            print("The cart is empty.")
            return

        for product, quantity in self.items:
            print(f"{product.name} x{quantity} - €{product.price * quantity:.2f}")
        print(f"Total: €{self.get_total():.2f}")


if __name__ == "__main__":
    product1 = Product("Apple", 0.75)
    product2 = Product("Bread", 2.50)

    cart = ShoppingCart()
    cart.add_item(product1, 3)
    cart.add_item(product2)
    cart.show_cart()
