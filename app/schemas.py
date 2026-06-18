from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime

class TransactionBase(BaseModel):
    """
    Base Pydantic model for a transaction.
    This defines the expected JSON payload for creating a transaction.
    """
    transaction_id: str = Field(..., description="Unique identifier from the external system")
    user_id: int = Field(..., description="ID of the user making the transaction")
    amount: float = Field(..., gt=0, description="Transaction amount (must be > 0)")
    currency: str = Field(..., description="3-letter currency code")
    timestamp: datetime = Field(..., description="ISO 8601 UTC Datetime")

    @field_validator('currency')
    @classmethod
    def validate_currency(cls, v):
        allowed_currencies = ['USD', 'EUR', 'INR']
        if v.upper() not in allowed_currencies:
            raise ValueError(f"Currency must be one of {allowed_currencies}")
        return v.upper()

class TransactionResponse(TransactionBase):
    """
    Schema for outgoing responses. 
    Includes database-specific fields like 'id' and 'status'.
    """
    id: int
    status: str

    # This tells Pydantic to read data even if it's an ORM model (SQLAlchemy) instead of a dict
    model_config = ConfigDict(from_attributes=True)