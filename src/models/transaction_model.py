from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database import Base
from src.utils.enums import TransactionType


class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

    amount: Mapped[Decimal] = mapped_column(Numeric(13, 2), nullable=False)

    account: Mapped["Account"] = relationship(back_populates="transactions", lazy="selectin")
    account_id: Mapped[int] = mapped_column(ForeignKey("accounts.id"))

    transaction_type: Mapped[TransactionType] = mapped_column(Enum(TransactionType), nullable=False)
