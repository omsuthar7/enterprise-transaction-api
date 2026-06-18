import pandas as pd
from app.database import engine

def get_analytics_summary() -> dict:
    """
    Reads the SQLite database directly into a Pandas DataFrame,
    performs data aggregation, and returns business metrics.
    """
    # 1. Load the database table into a Pandas DataFrame
    query = "SELECT * FROM transactions"
    df = pd.read_sql_query(query, con=engine)

    # If the database is empty, return a friendly message
    if df.empty:
        return {"message": "No transactions available for analysis."}

    # 2. Calculate Total Volume and Average Size
    total_volume = df['amount'].sum()
    avg_size = df['amount'].mean()

    # 3. Calculate Fraud Rate by Currency
    # Create a temporary column that is True (1) if Fraud, False (0) otherwise
    df['is_fraud'] = df['status'] == 'Fraud'
    
    # Group the data by 'currency' and calculate the percentage of fraud
    fraud_rate_series = df.groupby('currency')['is_fraud'].mean() * 100
    
    # Convert the pandas series to a standard Python dictionary so FastAPI can return it as JSON
    fraud_rate_dict = fraud_rate_series.to_dict()

    return {
        "total_processing_volume": float(total_volume),
        "average_transaction_size": float(avg_size),
        "fraud_rate_by_currency_percentage": fraud_rate_dict
    }