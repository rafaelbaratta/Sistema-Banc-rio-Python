from datetime import date

from sqlalchemy import Date, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from src.models.customer_model import Customer


class NaturalPerson(Customer):
    __tablename__ = "natural_people"

    id: Mapped[int] = mapped_column(ForeignKey("customers.id"), primary_key=True)

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    cpf: Mapped[str] = mapped_column(String(11), unique=True, nullable=False)
    birth_date: Mapped[date] = mapped_column(Date, nullable=False)

    __mapper_args__ = {
        "polymorphic_identity": "natural_person",
    }
