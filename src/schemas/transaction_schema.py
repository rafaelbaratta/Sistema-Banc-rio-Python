from pydantic import BaseModel, PositiveFloat

from src.utils.enums import TransactionType


class TransactionCreate(BaseModel):
    account_id: int

    transaction_type: TransactionType
    amount: PositiveFloat


class TransferCreate(BaseModel):
    origin_account_id: int
    destination_account_id: int

    amount: PositiveFloat
