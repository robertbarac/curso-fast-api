from models import Customer, Transaction, TransactionCreate
from fastapi import APIRouter
from sqlmodel import select
from db import SessionDep
from fastapi import HTTPException, status

router = APIRouter(tags=["transactions"])

@router.post("/transactions", status_code=status.HTTP_201_CREATED)
async def create_transaction(transaction_data: TransactionCreate, session: SessionDep):
    transaction_data_dict = transaction_data.model_dump()
    customer = session.get(Customer, transaction_data_dict.get("customer_id"))
    if not customer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
    transaction_db = Transaction.model_validate(transaction_data_dict)
    # transaction_db.customer = customer
    session.add(transaction_db)
    session.commit()
    session.refresh(transaction_db)
    return transaction_db


@router.get("/transactions")
async def get_transactions(session: SessionDep):
    query = select(Transaction)
    transactions = session.exec(query).all()
    return transactions
