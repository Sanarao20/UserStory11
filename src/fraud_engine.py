from collections import defaultdict
from datetime import datetime, timedelta

class FraudEngine:

    def __init__(self):
        self.customer_txn_times = defaultdict(list)

    def detect_fraud(self, txn, merchant):
        reasons = []
        amount = float(txn['transaction_amount'])

        # Rule 1
        if amount > 100000:
            reasons.append("HIGH_VALUE_TRANSACTION")

        # Rule 2
        if txn['country'] != merchant['country']:
            reasons.append("CROSS_BORDER_TRANSACTION")

        # Rule 4
        if txn['payment_method'] == "CRYPTO" and amount > 50000:
            reasons.append("CRYPTO_HIGH_VALUE")

        # Rule 3 (Rapid)
        txn_time = datetime.strptime(txn['transaction_time'], "%Y-%m-%d %H:%M:%S")
        cust_id = txn['customer_id']

        self.customer_txn_times[cust_id].append(txn_time)

        recent = [
            t for t in self.customer_txn_times[cust_id]
            if txn_time - t <= timedelta(minutes=2)
        ]

        if len(recent) > 3:
            reasons.append("RAPID_TRANSACTIONS")

        if reasons:
            return True, "|".join(reasons)
        return False, ""