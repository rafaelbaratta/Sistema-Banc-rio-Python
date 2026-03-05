from typing import List, Union

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import with_polymorphic

from src.models.customer_model import Customer
from src.models.legal_entity_model import LegalEntity
from src.models.natural_person_model import NaturalPerson


class CustomerRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def read_by_id(self, id: int) -> Customer:
        customer = (await self.session.execute(select(Customer).filter_by(id=id))).scalars().first()
        return customer

    async def read_all(self, limit: int, offset: int) -> List[Union[NaturalPerson, LegalEntity]]:
        poly = with_polymorphic(Customer, [NaturalPerson, LegalEntity])
        query = select(poly).limit(limit).offset(offset)
        result = await self.session.execute(query)
        return result.scalars().all()
