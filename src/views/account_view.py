from datetime import datetime

from pydantic import BaseModel, ConfigDict, NonNegativeFloat

from src.utils.enums import AccountType


class AccountResponse(BaseModel):
    owner_id: int

    agency: str
    number: str
    created_at: datetime
    account_type: AccountType
    balance: NonNegativeFloat

    model_config = ConfigDict(from_attributes=True)


class CurrentAccountResponse(AccountResponse):
    limit: NonNegativeFloat
    maintenance_fee: NonNegativeFloat


class SavingsAccountResponse(AccountResponse):
    annual_percentage_yield: NonNegativeFloat


class AccountSmallResponse(BaseModel):
    id: int
    owner_id: int
    agency: str

    model_config = ConfigDict(from_attributes=True)
