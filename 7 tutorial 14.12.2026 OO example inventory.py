class InventoryItem:
    def __init__(self, name, quantity, price):
        self.name = name
        self.quantity = quantity
        self.price = price

    def update_quantity(self, amount):
        if self.quantity + amount < 0:
            raise ValueError("Inventory cannot be negative")
        self.quantity += amount

    def total_value(self):
        return self.quantity * self.price


class Inventory:
    def __init__(self):
        self.items = {}

    def add_item(self, item):
        if item.name in self.items:
            self.items[item.name].update_quantity(item.quantity)
        else:
            self.items[item.name] = item

    def remove_item(self, name):
        if name not in self.items:
            raise KeyError(f"Item '{name}' not found")
        del self.items[name]

    def get_item(self, name):
        if name not in self.items:
            raise KeyError(f"Item '{name}' not found")
        return self.items[name]

    def total_value(self):
        return sum(item.total_value() for item in self.items.values())


# Example usage
inventory = Inventory()
inventory.add_item(InventoryItem("Laptop", 5, 800))
inventory.add_item(InventoryItem("Mouse", 20, 25))

for item in inventory.items.values():
    print(item.name + ": " + str(item.quantity) + " units - £" + format(item.price, ".2f") + " each")

print("Total inventory value: £" + format(inventory.total_value(), ".2f") )
