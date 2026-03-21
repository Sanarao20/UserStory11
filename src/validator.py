from datetime import datetime
import logging

logger = logging.getLogger(__name__)

def validate_transaction(txn, merchants):
    try:
        # Rule 1: Merchant must exist
        if txn['merchant_id'] not in merchants:
            logger.warning(f"Invalid merchant: {txn}")
            #print(f"Invalid merchant: {txn}")
            return False

        merchant = merchants[txn['merchant_id']]

        # Rule 2: Merchant must be ACTIVE
        if merchant['status'] == 'BLOCKED':
            logger.warning(f"Blocked merchant: {txn}")
            #print(f"Blocked merchant: {txn}")
            return False

        # Rule 3: Amount must be > 0
        try:
            amount = float(txn['transaction_amount'])
            if amount <= 0:
                logger.warning(f"Invalid amount: {txn}")
                #print(f"Invalid amount: {txn}")
                return False
        except:
            logger.warning(f"Amount parsing error: {txn}")
            #print(f"Amount parsing error: {txn}")
            return False

        # Rule 4: Timestamp must be valid
        try:
            datetime.strptime(txn['transaction_time'], "%Y-%m-%d %H:%M:%S")
        except:
            logger.warning(f"Invalid timestamp: {txn}")
           # print(f"Invalid timestamp: {txn}")
            return False

        return True

    except Exception as e:
        logger.error(f"Validation error: {e}")
        #print(f"Validation error: {txn}")
        return False