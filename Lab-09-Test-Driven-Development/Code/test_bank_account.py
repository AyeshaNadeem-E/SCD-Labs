import unittest
from bank_account import BankAccount

class TestBankAccount(unittest.TestCase):

    def setUp(self):
        self.account = BankAccount()

    def test_new_account(self):
        self.assertEqual(self.account.get_balance(), 0)

    def test_two_deposits(self):
        self.account.deposit(300)
        self.account.deposit(150)
        self.assertEqual(self.account.get_balance(), 450)

    def test_partial_withdrawal(self):
        self.account.deposit(800)
        self.account.withdraw(250)
        self.assertEqual(self.account.get_balance(), 550)

    def test_full_withdrawal(self):
        self.account.deposit(400)
        self.account.withdraw(400)
        self.assertEqual(self.account.get_balance(), 0)

    def test_invalid_deposits(self):
        self.account.deposit(200)

        for amount in [0, -50]:
            self.assertFalse(self.account.deposit(amount))
            self.assertEqual(self.account.get_balance(), 200)

    def test_invalid_withdrawals(self):
        self.account.deposit(200)

        for amount in [0, -50, 201]:
            self.assertFalse(self.account.withdraw(amount))
            self.assertEqual(self.account.get_balance(), 200)


if __name__ == "__main__":
    unittest.main()
