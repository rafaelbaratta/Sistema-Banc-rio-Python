from enum import Enum


class CustomerType(str, Enum):
    NATURAL = "natural_person"
    LEGAL = "legal_entity"


class AccountType(str, Enum):
    CURRENT = "current_account"
    SAVINGS = "savings_account"


class TransactionType(str, Enum):
    DEPOSIT = "deposit"
    WITHDRAWAL = "withdrawal"
    TRANSFER_IN = "transfer_in"
    TRANSFER_OUT = "transfer_out"
    PAYMENT = "payment"
