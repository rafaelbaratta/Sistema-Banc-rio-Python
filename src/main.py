from contextlib import asynccontextmanager

from fastapi import FastAPI

import src.models
from src.controllers import (
    account_controller,
    auth_controller,
    current_account_controller,
    customer_controller,
    legal_entity_controller,
    natural_person_controller,
    savings_account_controller,
    transaction_controller,
)
from src.database import Base, engine
from src.exception_handlers import (
    account_not_found_handler,
    cnpj_already_exists_handler,
    cpf_already_exists_handler,
    customer_not_found_handler,
    email_already_exists_handler,
    invalid_transfer,
    limit_exceeded,
    not_enough_money,
    phone_already_exists_handler,
)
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


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(title="API de Sistema Bancário", lifespan=lifespan)


app.include_router(auth_controller.router)
app.include_router(customer_controller.router)
app.include_router(natural_person_controller.router)
app.include_router(legal_entity_controller.router)
app.include_router(account_controller.router)
app.include_router(current_account_controller.router)
app.include_router(savings_account_controller.router)
app.include_router(transaction_controller.router)

app.add_exception_handler(CustomerNotFound, customer_not_found_handler)
app.add_exception_handler(CPFAlreadyExists, cpf_already_exists_handler)
app.add_exception_handler(CNPJAlreadyExists, cnpj_already_exists_handler)
app.add_exception_handler(EmailAlreadyExists, email_already_exists_handler)
app.add_exception_handler(PhoneAlreadyExists, phone_already_exists_handler)
app.add_exception_handler(AccountNotFound, account_not_found_handler)
app.add_exception_handler(NotEnoughMoney, not_enough_money)
app.add_exception_handler(LimitExceeded, limit_exceeded)
app.add_exception_handler(InvalidTransfer, invalid_transfer)
