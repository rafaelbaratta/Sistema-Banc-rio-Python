from datetime import datetime

from pydantic import BaseModel, ConfigDict, PositiveFloat

from src.utils.enums import TransactionType


class TransactionResponse(BaseModel):
    account_id: int

    transaction_type: TransactionType
    amount: PositiveFloat

    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)
