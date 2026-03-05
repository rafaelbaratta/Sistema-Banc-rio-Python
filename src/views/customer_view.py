from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr

from src.views.address_view import AddressResponse


class CustomerResponse(BaseModel):
    email: EmailStr
    address: AddressResponse
    phone: str

    model_config = ConfigDict(from_attributes=True)


class NaturalPersonResponse(CustomerResponse):
    name: str
    cpf: str
    birth_date: date

    customer_type: Literal["natural_person"]


class LegalEntityResponse(CustomerResponse):
    company_name: str
    trade_name: str
    cnpj: str
    foundation_date: date

    customer_type: Literal["legal_entity"]


class CustomerSmallResponse(BaseModel):
    id: int

    model_config = ConfigDict(from_attributes=True)


class NaturalPersonSmallResponse(CustomerSmallResponse):
    name: str


class LegalEntitySmallResponse(CustomerSmallResponse):
    company_name: str
    trade_name: str
