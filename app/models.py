from sqlalchemy import Column, Integer, String, Float, DateTime
from app.database import Base
from datetime import datetime, timezone

class Transaction(Base):
    """
    SQLAlchemy Model representing the 'transactions' table in SQLite.
    """
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    
    # We expect an external transaction_id from the incoming payload
    transaction_id = Column(String, unique=True, index=True, nullable=False)
    
    user_id = Column(Integer, index=True, nullable=False)
    amount = Column(Float, nullable=False)
    currency = Column(String, nullable=False)
    
    # UTC timestamp for when the transaction occurred
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    
    # Status can be 'Pending', 'Approved', or 'Fraud'
    status = Column(String, default="Pending", nullable=False)