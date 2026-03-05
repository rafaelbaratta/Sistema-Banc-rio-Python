from typing import List

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from src.models.natural_person_model import NaturalPerson


class NaturalPersonRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, natural_person: NaturalPerson) -> NaturalPerson:
        self.session.add(natural_person)
        await self.session.commit()
        await self.session.refresh(natural_person)
        return natural_person

    async def read_all(self, limit: int, offset: int) -> List[NaturalPerson]:
        query = select(NaturalPerson).limit(limit).offset(offset)
        result = await self.session.execute(query)
        return result.scalars().all()

    async def read_by_id(self, id: int) -> NaturalPerson:
        natural_person = (await self.session.execute(select(NaturalPerson).filter_by(id=id))).scalars().first()
        return natural_person

    async def read_by_cpf(self, cpf: str) -> NaturalPerson:
        natural_person = (
            await self.session.execute(select(NaturalPerson.id, NaturalPerson.name).filter_by(cpf=cpf))
        ).first()
        return natural_person

    async def update(self, id: int, updated_np: dict) -> NaturalPerson:
        natural_person = await self.read_by_id(id)

        if not natural_person:
            return False

        address_data = updated_np.pop("address", None)

        for key, value in updated_np.items():
            setattr(natural_person, key, value)

        if address_data:
            for key, value in address_data.items():
                setattr(natural_person.address, key, value)

        await self.session.commit()
        await self.session.refresh(natural_person)

        return natural_person

    async def delete(self, id: int) -> bool:
        natural_person = (await self.session.execute(select(NaturalPerson).filter_by(id=id))).scalars().first()

        if not natural_person:
            return False

        await self.session.delete(natural_person)
        await self.session.commit()

        return True
