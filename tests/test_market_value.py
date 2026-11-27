import unittest
from market_value import DisabledProvider, CURRENCIES

class DisabledProviderTests(unittest.TestCase):
    def test_unknown_not_zero(self):
        for currency in CURRENCIES:
            q = DisabledProvider().quote(currency)
            self.assertIsNone(q.price)
            self.assertIsNone(q.observed_at)
            self.assertIsNone(q.source)
            self.assertEqual(q.status, "unavailable")

    def test_invalid_currency(self):
        with self.assertRaises(ValueError):
            DisabledProvider().quote("UNKNOWN")

    def test_invalid_denomination(self):
        with self.assertRaises(ValueError):
            DisabledProvider().quote("DZUV", "UNKNOWN")
