class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def show_info(self):
        print(f"Produkt: {self.name}")
        print(f"Preis: {self.price:.2f} €")
        print(f"Lagerbestand: {self.quantity} Stück")

    def total_value(self):
        return self.price * self.quantity


keyboard = Product("Keyboard", 49.90, 10)
mouse = Product("Mouse", 19.90, 25)

keyboard.show_info()
print(f"Lagerwert: {keyboard.total_value():.2f} €")

print()

mouse.show_info()
print(f"Lagerwert: {mouse.total_value():.2f} €")
