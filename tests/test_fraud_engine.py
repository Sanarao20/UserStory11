import unittest
from src.fraud_engine import FraudEngine

class TestFraudEngine(unittest.TestCase):

    def setUp(self):
        self.engine = FraudEngine()
        self.merchant = {"country": "IN"}

    def test_high_value_transaction_flag(self):
        txn = {"transaction_amount": "200000", "country": "IN", "payment_method": "CARD", "transaction_time": "2025-01-01 10:00:00", "customer_id": "C1"}
        flag, _ = self.engine.detect_fraud(txn, self.merchant)
        self.assertTrue(flag)

    def test_cross_border_transaction_flag(self):
        txn = {"transaction_amount": "100", "country": "US", "payment_method": "CARD", "transaction_time": "2025-01-01 10:00:00", "customer_id": "C1"}
        flag, _ = self.engine.detect_fraud(txn, self.merchant)
        self.assertTrue(flag)

    def test_crypto_high_value_flag(self):
        txn = {"transaction_amount": "60000", "country": "IN", "payment_method": "CRYPTO", "transaction_time": "2025-01-01 10:00:00", "customer_id": "C1"}
        flag, _ = self.engine.detect_fraud(txn, self.merchant)
        self.assertTrue(flag)

    def test_multiple_fraud_rules_trigger(self):
        txn = {"transaction_amount": "200000", "country": "US", "payment_method": "CRYPTO", "transaction_time": "2025-01-01 10:00:00", "customer_id": "C1"}
        flag, reason = self.engine.detect_fraud(txn, self.merchant)
        self.assertTrue(flag)
        self.assertIn("HIGH_VALUE_TRANSACTION", reason)

if __name__ == "__main__":
    unittest.main()