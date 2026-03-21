import unittest
from src.settlement_engine import calculate_settlement

class TestSettlement(unittest.TestCase):

    def setUp(self):
        self.merchants = {
            "M1": {"merchant_name": "Test"}
        }

    def test_settlement_only_valid_transactions(self):
        txns = [
            {"merchant_id": "M1", "transaction_amount": "100", "transaction_status": "VALID"},
            {"merchant_id": "M1", "transaction_amount": "200", "transaction_status": "SUSPICIOUS"}
        ]

        report = calculate_settlement(txns, self.merchants)
        self.assertEqual(report["M1"]["valid_transactions"], 1)

    def test_settlement_amount_calculation(self):
        txns = [
            {"merchant_id": "M1", "transaction_amount": "100", "transaction_status": "VALID"},
            {"merchant_id": "M1", "transaction_amount": "200", "transaction_status": "VALID"}
        ]

        report = calculate_settlement(txns, self.merchants)
        self.assertEqual(report["M1"]["settlement_amount"], 300.0)

if __name__ == "__main__":
    unittest.main()