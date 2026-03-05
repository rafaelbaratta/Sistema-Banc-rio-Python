from fastapi import Request, status
from fastapi.responses import JSONResponse

from src.exceptions import (
    AccountNotFound,
    CNPJAlreadyExists,
    CPFAlreadyExists,
    CustomerNotFound,
    EmailAlreadyExists,
    InvalidTransfer,
    LimitExceeded,
    NotEnoughMoney,
    PhoneAlreadyExists,
)


async def cnpj_already_exists_handler(request: Request, exc: CNPJAlreadyExists):
    return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": "CNPJ already exists"})


async def cpf_already_exists_handler(request: Request, exc: CPFAlreadyExists):
    return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": "CPF already exists"})


async def customer_not_found_handler(request: Request, exc: CustomerNotFound):
    return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"detail": "Customer not found"})


async def email_already_exists_handler(request: Request, exc: EmailAlreadyExists):
    return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": "E-mail already exists"})


async def phone_already_exists_handler(request: Request, exc: PhoneAlreadyExists):
    return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": "Phone already exists"})


async def account_not_found_handler(request: Request, exc: AccountNotFound):
    return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"detail": "Account not found"})


async def not_enough_money(request: Request, exc: NotEnoughMoney):
    return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": "Not enough money"})


async def limit_exceeded(request: Request, exc: LimitExceeded):
    return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": "Withdrawal/Transfer limit exceeded"})


async def invalid_transfer(request: Request, exc: InvalidTransfer):
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"detail": "Invalid transfer: Origin account and destination account can't be the same account"},
    )
