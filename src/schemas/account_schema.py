from decimal import Decimal

from pydantic import BaseModel, Field, field_validator


class AccountBase(BaseModel):
    owner_id: int

    agency: str = Field(default="001", min_length=3, max_length=3)
    app_password: str = Field(..., min_length=8, max_length=8)
    account_password: str = Field(..., min_length=6, max_length=6)

    @field_validator("agency")
    @classmethod
    def validate_agency(cls, value):
        if not value.isdigit():
            raise ValueError("Agency value must contain just numbers")
        return value

    @field_validator("app_password")
    @classmethod
    def validate_app_password(cls, value):
        if not value.isdigit():
            raise ValueError("App password must contain just numbers")
        return value

    @field_validator("account_password")
    @classmethod
    def validate_account_password(cls, value):
        if not value.isdigit():
            raise ValueError("Account password must contain just numbers")
        return value


class CurrentAccountCreate(AccountBase):
    limit: Decimal = Field(default=4000.00)
    maintenance_fee: Decimal = Field(default=25.00)


class SavingsAccountCreate(AccountBase):
    annual_percentage_yield: Decimal = Field(default=0.01)


class CurrentAccountUpdate(BaseModel):
    limit: Decimal
    maintenance_fee: Decimal


class SavingsAccountUpdate(BaseModel):
    annual_percentage_yield: Decimal
