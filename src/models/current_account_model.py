from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column

from src.models.account_model import Account


class CurrentAccount(Account):
    __tablename__ = "current_accounts"

    id: Mapped[int] = mapped_column(ForeignKey("accounts.id"), primary_key=True)

    limit: Mapped[Decimal] = mapped_column(Numeric(13, 2), default=4000.00)
    maintenance_fee: Mapped[Decimal] = mapped_column(Numeric(13, 2), default=25.00)

    __mapper_args__ = {
        "polymorphic_identity": "current_account",
    }
