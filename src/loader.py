import csv
import logging

logger = logging.getLogger(__name__)

def load_merchants(file_path):
    merchants = {}
    try:
        with open(file_path, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                merchants[row['merchant_id']] = row
        logger.info(f"Loaded {len(merchants)} merchants")
    except Exception as e:
        logger.error(f"Error loading merchants: {e}")
    return merchants


def load_transactions(file_path):
    transactions = []
    try:
        with open(file_path, mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                transactions.append(row)
        logger.info(f"Loaded {len(transactions)} transactions")
    except Exception as e:
        logger.error(f"Error loading transactions: {e}")
    return transactions