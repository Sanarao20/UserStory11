import logging
import os
from loader import load_merchants, load_transactions
from validator import validate_transaction
from fraud_engine import FraudEngine
from settlement_engine import calculate_settlement
from reporter import *

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = os.path.join(BASE_DIR, 'data')
OUTPUT_DIR = os.path.join(BASE_DIR, 'outputs')
LOG_DIR = os.path.join(BASE_DIR, 'logs')

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    filename=os.path.join(LOG_DIR, 'fraud_engine.log'),
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


def main():
    merchants_file = os.path.join(DATA_DIR, 'merchants.csv')
    transactions_file = os.path.join(DATA_DIR, 'transactions.csv')

    merchants = load_merchants(merchants_file)
    transactions = load_transactions(transactions_file)

    #print("\nSAMPLE MERCHANT:")
    #print(next(iter(merchants.values()), "No merchants loaded"))

    #print("\nAMPLE TRANSACTION:")
    #print(transactions[0] if transactions else "No transactions loaded")

    fraud_engine = FraudEngine()
    processed = []

    for txn in transactions:
        if not validate_transaction(txn, merchants):
            #print(f"Invalid transaction skipped: {txn}")
            continue

        merchant = merchants[txn['merchant_id']]

        fraud_flag, reason = fraud_engine.detect_fraud(txn, merchant)

        txn['fraud_flag'] = fraud_flag
        txn['fraud_reason'] = reason
        txn['transaction_status'] = "SUSPICIOUS" if fraud_flag else "VALID"

        processed.append(txn)

    print(f"\nProcessed transactions count: {len(processed)}\n")

    settlement = calculate_settlement(processed, merchants)

    write_processed_transactions(os.path.join(OUTPUT_DIR, 'processed_transactions.csv'), processed)
    write_settlement_report(os.path.join(OUTPUT_DIR, 'merchant_settlement_report.csv'), settlement)
    write_fraud_summary(os.path.join(OUTPUT_DIR, 'fraud_summary.json'), processed)


if __name__ == "__main__":
    main()