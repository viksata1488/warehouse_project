class Product:
    def __init__(self, product_id, name, quantity, price):
        self.product_id = product_id
        self.name = name
        self.quantity = quantity
        self.price = price

    def add_quantity(self, amount):
        self.quantity += amount

    def remove_quantity(self, amount):
        if amount <= self.quantity:
            self.quantity -= amount
            return True
        return False

    def update_price(self, new_price):
        self.price = new_price

    def show_info(self):
        return f"ID: {self.product_id} | Име: {self.name} | Количество: {self.quantity} | Цена: {self.price:.2f} лв."


class Warehouse:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def show_all_products(self):
        if not self.products:
            print("Няма налични продукти.")
            return

        for product in self.products:
            print(product.show_info())

    def find_product(self, product_id):
        for product in self.products:
            if product.product_id == product_id:
                return product
        return None

    def delete_product(self, product_id):
        product = self.find_product(product_id)

        if product:
            self.products.remove(product)
            return True

        return False

    def low_stock_products(self, limit=5):
        low_products = []

        for product in self.products:
            if product.quantity <= limit:
                low_products.append(product)

        return low_products
