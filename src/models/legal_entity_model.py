from datetime import date

from sqlalchemy import Date, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from src.models.customer_model import Customer


class LegalEntity(Customer):
    __tablename__ = "legal_entities"

    id: Mapped[int] = mapped_column(ForeignKey("customers.id"), primary_key=True)

    company_name: Mapped[str] = mapped_column(String(255), nullable=False)
    trade_name: Mapped[str] = mapped_column(String(255), nullable=False)
    cnpj: Mapped[str] = mapped_column(String(14), unique=True, nullable=False)
    foundation_date: Mapped[date] = mapped_column(Date, nullable=False)

    __mapper_args__ = {
        "polymorphic_identity": "legal_entity",
    }
