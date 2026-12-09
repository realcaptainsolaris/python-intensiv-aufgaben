class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def show_info(self):
        print(
            f"Produkt: {self.name} | Preis: {self.price:.2f} € | Menge: {self.quantity}"
        )


product_data = [
    "Keyboard;49.90;10",
    "Mouse;19.90;25",
    "Monitor;249.00;5",
    "USB-C Cable;9.90;50",
]

products = []

for data in product_data:
    name, price, quantity = data.split(";")

    product = Product(
        name,
        float(price),
        int(quantity),
    )

    products.append(product)


for product in products:
    product.show_info()
