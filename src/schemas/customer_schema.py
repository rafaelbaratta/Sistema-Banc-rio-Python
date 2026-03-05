from datetime import date

from pydantic import BaseModel, EmailStr, Field, field_validator

from src.schemas.address_schema import AddressSchema, AddressUpdateSchema
from src.utils.validations import Validations


class CustomerBase(BaseModel):
    email: EmailStr
    address: AddressSchema
    phone: str = Field(..., min_length=10, max_length=11)

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value):
        if not Validations.phone_valid(value):
            raise ValueError("Invalid phone number")
        return value


class NaturalPersonCreate(CustomerBase):
    name: str
    cpf: str = Field(..., min_length=11, max_length=11)
    birth_date: date

    @field_validator("cpf")
    @classmethod
    def validate_cpf(cls, value):
        if not Validations.cpf_valid(value):
            raise ValueError("Invalid CPF number")
        return value

    @field_validator("birth_date")
    @classmethod
    def validate_birth_date(cls, value):
        if not Validations.birth_date_valid(value):
            raise ValueError("Customer must be at least 18 years old")
        return value


class LegalEntityCreate(CustomerBase):
    company_name: str
    trade_name: str
    cnpj: str = Field(..., min_length=14, max_length=14)
    foundation_date: date

    @field_validator("cnpj")
    @classmethod
    def validate_cnpj(cls, value):
        if not Validations.cnpj_valid(value):
            raise ValueError("Invalid CNPJ number")
        return value


class CustomerUpdateBase(BaseModel):
    email: EmailStr | None = None
    address: AddressUpdateSchema | None = None
    phone: str | None = Field(default=None, min_length=10, max_length=11)

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value):
        if value is not None and not Validations.phone_valid(value):
            raise ValueError("Invalid phone number")
        return value


class NaturalPersonUpdate(CustomerUpdateBase):
    name: str | None = None


class LegalEntityUpdate(CustomerUpdateBase):
    company_name: str | None = None
    trade_name: str | None = None
