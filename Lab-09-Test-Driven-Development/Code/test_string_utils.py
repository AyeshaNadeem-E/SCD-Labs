import unittest
from string_utils import reverse_string, is_palindrome, count_vowels

class TestStringUtils(unittest.TestCase):

    def test_reverse(self):
        self.assertEqual(reverse_string("Python"), "nohtyP")

    def test_reverse_spaces(self):
        self.assertEqual(reverse_string("Hi 2"), "2 iH")

    def test_palindrome(self):
        self.assertTrue(is_palindrome("Madam"))

    def test_palindrome_spaces(self):
        self.assertTrue(is_palindrome("Nurses run"))

    def test_not_palindrome(self):
        self.assertFalse(is_palindrome("Hello"))

    def test_vowels(self):
        self.assertEqual(count_vowels("Education"), 5)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("Sky"), 0)

    def test_empty_string(self):
        self.assertEqual(reverse_string(""), "")
        self.assertTrue(is_palindrome(""))
        self.assertEqual(count_vowels(""), 0)


if __name__ == "__main__":
    unittest.main()
