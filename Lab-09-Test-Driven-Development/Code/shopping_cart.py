class ShoppingCart:

    def __init__(self):
        self.products = []
        self.discount = 0

    def add_item(self, name, price, quantity):
        if price <= 0 or quantity <= 0:
            return False

        for product in self.products:
            if product["name"] == name:
                product["quantity"] += quantity
                return True

        self.products.append({
            "name": name,
            "price": price,
            "quantity": quantity
        })
        return True

    def remove_item(self, name):
        for product in self.products:
            if product["name"] == name:
                self.products.remove(product)
                return True

        return False

    def get_total(self):
        total = 0

        for product in self.products:
            total += product["price"] * product["quantity"]

        saving = total * self.discount / 100
        return total - saving

    def get_item_count(self):
        count = 0

        for product in self.products:
            count += product["quantity"]

        return count

    def apply_discount(self, percentage):
        if percentage < 0 or percentage > 100:
            return False

        self.discount = percentage
        return True
