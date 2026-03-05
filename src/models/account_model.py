from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database import Base
from src.utils.enums import AccountType


class Account(Base):
    __tablename__ = "accounts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

    agency: Mapped[str] = mapped_column(String(3), default="001")
    number: Mapped[str] = mapped_column(String(9), unique=True, nullable=False, default="0")
    balance: Mapped[Decimal] = mapped_column(Numeric(13, 2), default=0.00)

    app_password: Mapped[str] = mapped_column(String(8), nullable=False)
    account_password: Mapped[str] = mapped_column(String(6), nullable=False)

    owner: Mapped["Customer"] = relationship(back_populates="accounts", lazy="selectin")
    owner_id: Mapped[int] = mapped_column(ForeignKey("customers.id"))

    transactions: Mapped[list["Transaction"]] = relationship(
        back_populates="account",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    account_type: Mapped[AccountType] = mapped_column(Enum(AccountType), nullable=False)

    __mapper_args__ = {
        "polymorphic_identity": "account",
        "polymorphic_on": account_type,
    }
