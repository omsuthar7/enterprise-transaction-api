from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Transaction
from app.schemas import TransactionBase, TransactionResponse
from app.services.fraud_engine import evaluate_transaction_fraud

router = APIRouter(
    prefix="/api/v1/transactions",
    tags=["Transactions"]
)

@router.post("/", response_model=TransactionResponse, status_code=status.HTTP_201_CREATED)
def create_transaction(transaction: TransactionBase, db: Session = Depends(get_db)):
    """
    Ingest a new transaction and run Fraud Engine checks before saving.
    """
    existing_txn = db.query(Transaction).filter(Transaction.transaction_id == transaction.transaction_id).first()
    if existing_txn:
        raise HTTPException(status_code=400, detail="Transaction ID already exists")

    # Determine status using our Advanced SQL Fraud Engine
    final_status = evaluate_transaction_fraud(
        db=db, 
        user_id=transaction.user_id, 
        amount=transaction.amount
    )

    db_transaction = Transaction(
        transaction_id=transaction.transaction_id,
        user_id=transaction.user_id,
        amount=transaction.amount,
        currency=transaction.currency,
        timestamp=transaction.timestamp,
        status=final_status
    )
    
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    
    return db_transaction

@router.get("/{transaction_id}", response_model=TransactionResponse)
def get_transaction(transaction_id: str, db: Session = Depends(get_db)):
    """
    Retrieve a specific transaction by its external transaction_id.
    """
    db_transaction = db.query(Transaction).filter(Transaction.transaction_id == transaction_id).first()
    if db_transaction is None:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return db_transaction