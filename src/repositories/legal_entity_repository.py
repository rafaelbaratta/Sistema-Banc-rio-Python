from typing import List

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from src.models.legal_entity_model import LegalEntity


class LegalEntityRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, legal_entity: LegalEntity) -> LegalEntity:
        self.session.add(legal_entity)
        await self.session.commit()
        await self.session.refresh(legal_entity)
        return legal_entity

    async def read_all(self, limit: int, offset: int) -> List[LegalEntity]:
        query = select(LegalEntity).limit(limit).offset(offset)
        result = await self.session.execute(query)
        return result.scalars().all()

    async def read_by_id(self, id: int) -> LegalEntity:
        legal_entity = (await self.session.execute(select(LegalEntity).filter_by(id=id))).scalars().first()
        return legal_entity

    async def read_by_cnpj(self, cnpj: str) -> LegalEntity:
        legal_entity = (
            await self.session.execute(
                select(LegalEntity.id, LegalEntity.trade_name, LegalEntity.company_name).filter_by(cnpj=cnpj)
            )
        ).first()
        return legal_entity

    async def update(self, id: int, updated_le: dict) -> LegalEntity:
        legal_entity = await self.read_by_id(id)

        if not legal_entity:
            return False

        address_data = updated_le.pop("address", None)

        for key, value in updated_le.items():
            setattr(legal_entity, key, value)

        if address_data:
            for key, value in address_data.items():
                setattr(legal_entity.address, key, value)

        await self.session.commit()
        await self.session.refresh(legal_entity)

        return legal_entity

    async def delete(self, id: int) -> bool:
        legal_entity = (await self.session.execute(select(LegalEntity).filter_by(id=id))).scalars().first()

        if not legal_entity:
            return False

        await self.session.delete(legal_entity)
        await self.session.commit()

        return True
