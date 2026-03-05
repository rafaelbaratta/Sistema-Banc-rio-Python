from datetime import datetime

from sqlalchemy import DateTime, Enum, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database import Base
from src.utils.enums import CustomerType


class Customer(Base):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    registered_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    phone: Mapped[str] = mapped_column(String(11), unique=True, nullable=False)

    accounts: Mapped[list["Account"]] = relationship(
        back_populates="owner",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    address: Mapped["Address"] = relationship(
        back_populates="customer",
        cascade="all, delete-orphan",
        lazy="selectin",
        uselist=False,
    )

    customer_type: Mapped[CustomerType] = mapped_column(Enum(CustomerType), nullable=False)

    __mapper_args__ = {
        "polymorphic_identity": "customer",
        "polymorphic_on": customer_type,
    }
