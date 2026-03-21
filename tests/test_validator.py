import unittest
from src.validator import validate_transaction

class TestValidator(unittest.TestCase):

    def setUp(self):
        self.merchants = {
            "M1": {"status": "ACTIVE"}
        }

    def test_invalid_merchant_rejected(self):
        txn = {"merchant_id": "M2", "transaction_amount": "100", "transaction_time": "2025-01-01 10:00:00"}
        self.assertFalse(validate_transaction(txn, self.merchants))

    def test_blocked_merchant_rejected(self):
        self.merchants["M1"]["status"] = "BLOCKED"
        txn = {"merchant_id": "M1", "transaction_amount": "100", "transaction_time": "2025-01-01 10:00:00"}
        self.assertFalse(validate_transaction(txn, self.merchants))

    def test_negative_amount_rejected(self):
        txn = {"merchant_id": "M1", "transaction_amount": "-10", "transaction_time": "2025-01-01 10:00:00"}
        self.assertFalse(validate_transaction(txn, self.merchants))

    def test_invalid_timestamp_handling(self):
        txn = {"merchant_id": "M1", "transaction_amount": "100", "transaction_time": "invalid"}
        self.assertFalse(validate_transaction(txn, self.merchants))

if __name__ == "__main__":
    unittest.main()