from sqlalchemy.orm import Session
from sqlalchemy import text

def evaluate_transaction_fraud(db: Session, user_id: int, amount: float) -> str:
    """
    Evaluates a transaction for fraud using hard thresholds and Advanced SQL.
    Returns 'Approved' or 'Fraud'.
    """
    # 1. Hard Threshold Check
    if amount > 10000:
        return "Fraud"

    # 2. Velocity Fraud Check using Advanced SQL Window Functions
    # We use SQLite's strftime('%s') to convert timestamps to seconds.
    # 600 seconds = 10 minutes.
    # This query partitions by the user and counts how many transactions 
    # occurred in the 10-minute window preceding the latest transaction.
    velocity_query = text("""
        SELECT COUNT(id) OVER (
            PARTITION BY user_id 
            ORDER BY CAST(strftime('%s', timestamp) AS INTEGER)
            RANGE BETWEEN 600 PRECEDING AND CURRENT ROW
        ) as recent_count
        FROM transactions
        WHERE user_id = :user_id
        ORDER BY timestamp DESC
        LIMIT 1;
    """)

    result = db.execute(velocity_query, {"user_id": user_id}).fetchone()
    
    # If a result exists, extract the count. If no past transactions, count is 0.
    # We check >= 4 because this current transaction being evaluated will be the 5th.
    recent_count = result[0] if result else 0
    
    if recent_count >= 4:
        return "Fraud"

    return "Approved"