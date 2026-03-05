from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column

from src.models.account_model import Account


class SavingsAccount(Account):
    __tablename__ = "savings_accounts"

    id: Mapped[int] = mapped_column(ForeignKey("accounts.id"), primary_key=True)

    annual_percentage_yield: Mapped[Decimal] = mapped_column(Numeric(4, 3), default=0.01)

    __mapper_args__ = {
        "polymorphic_identity": "savings_account",
    }
