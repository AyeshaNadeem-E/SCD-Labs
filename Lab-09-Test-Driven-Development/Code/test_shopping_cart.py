import unittest
from shopping_cart import ShoppingCart

class TestShoppingCart(unittest.TestCase):

    def setUp(self):
        self.cart = ShoppingCart()

    def test_empty_cart(self):
        self.assertEqual(self.cart.get_item_count(), 0)
        self.assertEqual(self.cart.get_total(), 0)

    def test_two_products(self):
        self.cart.add_item("Pencil", 20, 3)
        self.cart.add_item("Notebook", 120, 2)
        self.assertEqual(self.cart.get_item_count(), 5)
        self.assertEqual(self.cart.get_total(), 300)

    def test_repeat_product(self):
        self.cart.add_item("Pen", 30, 2)
        self.cart.add_item("Pen", 30, 3)
        self.assertEqual(self.cart.get_item_count(), 5)
        self.assertEqual(self.cart.get_total(), 150)
        self.cart.remove_item("Pen")
        self.assertEqual(self.cart.get_item_count(), 0)

    def test_invalid_price(self):
        for price in [0, -20]:
            self.assertFalse(self.cart.add_item("Pen", price, 2))
            self.assertEqual(self.cart.get_item_count(), 0)

    def test_invalid_quantity(self):
        self.cart.add_item("Pen", 30, 2)
        for quantity in [0, -1]:
            self.assertFalse(self.cart.add_item("Pen", 30, quantity))
            self.assertEqual(self.cart.get_item_count(), 2)

    def test_remove_product(self):
        self.cart.add_item("Pen", 30, 2)
        self.cart.add_item("Bag", 900, 1)
        self.assertTrue(self.cart.remove_item("Pen"))
        self.assertEqual(self.cart.get_total(), 900)
        self.assertEqual(self.cart.get_item_count(), 1)

    def test_missing_product(self):
        self.cart.add_item("Bag", 900, 1)
        self.assertFalse(self.cart.remove_item("Pen"))
        self.assertEqual(self.cart.get_total(), 900)

    def test_discount(self):
        self.cart.add_item("Book", 250, 2)
        self.cart.apply_discount(20)
        self.assertEqual(self.cart.get_total(), 400)

    def test_discount_limits(self):
        self.cart.add_item("Book", 250, 1)
        self.cart.apply_discount(100)
        self.assertEqual(self.cart.get_total(), 0)
        self.cart.apply_discount(0)
        self.assertEqual(self.cart.get_total(), 250)

    def test_invalid_discount(self):
        self.cart.add_item("Book", 250, 1)
        self.cart.apply_discount(10)
        for rate in [-1, 101]:
            self.assertFalse(self.cart.apply_discount(rate))
            self.assertEqual(self.cart.get_total(), 225)


if __name__ == "__main__":
    unittest.main()
