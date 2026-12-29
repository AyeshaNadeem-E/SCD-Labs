import unittest
from temperature import to_celsius, to_fahrenheit
class TestTemperature(unittest.TestCase):
    def test_freezing(self):
        self.assertEqual(to_celsius(32), 0)
        self.assertEqual(to_fahrenheit(0), 32)

    def test_boiling(self):
        self.assertEqual(to_celsius(212), 100)
        self.assertEqual(to_fahrenheit(100), 212)

    def test_minus_forty(self):
        self.assertEqual(to_celsius(-40), -40)
        self.assertEqual(to_fahrenheit(-40), -40)

    def test_zero_fahrenheit(self):
        self.assertAlmostEqual(to_celsius(0), -17.7778, places=4)

    def test_decimal(self):
        self.assertAlmostEqual(to_celsius(98.6), 37)
        self.assertAlmostEqual(to_fahrenheit(36.5), 97.7)

    def test_absolute_zero(self):
        self.assertAlmostEqual(to_celsius(-459.67), -273.15)
        self.assertAlmostEqual(to_fahrenheit(-273.15), -459.67)


if __name__ == "__main__":
    unittest.main()
