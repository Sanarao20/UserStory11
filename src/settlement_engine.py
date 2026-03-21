from collections import defaultdict

def calculate_settlement(transactions, merchants):
    report = defaultdict(lambda: {
        "merchant_name": "",
        "total_transactions": 0,
        "valid_transactions": 0,
        "fraud_transactions": 0,
        "settlement_amount": 0.0
    })

    for txn in transactions:
        mid = txn['merchant_id']
        report[mid]["merchant_name"] = merchants[mid]['merchant_name']
        report[mid]["total_transactions"] += 1

        if txn['transaction_status'] == "VALID":
            report[mid]["valid_transactions"] += 1
            report[mid]["settlement_amount"] += float(txn['transaction_amount'])
        else:
            report[mid]["fraud_transactions"] += 1

    return report