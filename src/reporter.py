import csv
import json
import logging

logger = logging.getLogger(__name__)


def write_processed_transactions(file_path, transactions):
    try:
        if not transactions:
            logger.warning("No processed transactions to write.")
            #print("No processed transactions to write.")
            return

        keys = transactions[0].keys()

        with open(file_path, 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=keys)
            writer.writeheader()
            writer.writerows(transactions)

        logger.info(f"Processed transactions written to {file_path}")

    except Exception as e:
        logger.error(f"Error writing processed transactions: {e}")


def write_settlement_report(file_path, report):
    """
    Writes merchant settlement report to CSV.
    """
    try:
        with open(file_path, 'w', newline='') as file:
            fieldnames = [
                "merchant_id",
                "merchant_name",
                "total_transactions",
                "valid_transactions",
                "fraud_transactions",
                "settlement_amount"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for mid, data in report.items():
                writer.writerow({
                    "merchant_id": mid,
                    **data
                })

        logger.info(f"Settlement report written to {file_path}")

    except Exception as e:
        logger.error(f"Error writing settlement report: {e}")


def write_fraud_summary(file_path, transactions):
    """
    Writes fraud summary metrics to JSON.
    """
    try:
        summary = {
            "total_transactions": len(transactions),
            "valid_transactions": 0,
            "fraud_transactions": 0,
            "high_value_frauds": 0,
            "cross_border_frauds": 0,
            "rapid_transaction_frauds": 0
        }

        for txn in transactions:
            if txn['transaction_status'] == "VALID":
                summary["valid_transactions"] += 1
            else:
                summary["fraud_transactions"] += 1

                if "HIGH_VALUE_TRANSACTION" in txn['fraud_reason']:
                    summary["high_value_frauds"] += 1
                if "CROSS_BORDER_TRANSACTION" in txn['fraud_reason']:
                    summary["cross_border_frauds"] += 1
                if "RAPID_TRANSACTIONS" in txn['fraud_reason']:
                    summary["rapid_transaction_frauds"] += 1

        with open(file_path, 'w') as file:
            json.dump(summary, file, indent=4)

        logger.info(f"Fraud summary written to {file_path}")

    except Exception as e:
        logger.error(f"Error writing fraud summary: {e}")