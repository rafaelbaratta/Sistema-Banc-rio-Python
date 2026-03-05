from typing import List

from sqlalchemy.exc import IntegrityError

from src.exceptions import CNPJAlreadyExists, CustomerNotFound, EmailAlreadyExists, PhoneAlreadyExists
from src.models.address_model import Address
from src.models.legal_entity_model import LegalEntity
from src.schemas.customer_schema import LegalEntityCreate, LegalEntityUpdate


class LegalEntityService:

    def __init__(self, repo):
        self.repo = repo

    async def register_legal_entity(self, legal_entity: LegalEntityCreate) -> LegalEntity:
        new_legal_entity = LegalEntity(
            company_name=legal_entity.company_name,
            trade_name=legal_entity.trade_name,
            cnpj=legal_entity.cnpj,
            email=legal_entity.email,
            phone=legal_entity.phone,
            foundation_date=legal_entity.foundation_date,
            address=Address(**legal_entity.address.model_dump()),
        )

        try:
            return await self.repo.save(new_legal_entity)
        except IntegrityError as e:
            orig = str(e.orig)
            if "cnpj" in orig:
                raise CNPJAlreadyExists
            elif "phone" in orig:
                raise PhoneAlreadyExists
            elif "email" in orig:
                raise EmailAlreadyExists
            else:
                raise

    async def read_all_legal_entities(self, limit: int, offset: int) -> List[LegalEntity]:
        return await self.repo.read_all(limit, offset)

    async def read_legal_entity_by_id(self, id: int) -> LegalEntity:
        legal_entity = await self.repo.read_by_id(id)

        if not legal_entity:
            raise CustomerNotFound

        return legal_entity

    async def read_legal_entity_by_cnpj(self, cnpj: str) -> LegalEntity:
        legal_entity = await self.repo.read_by_cnpj(cnpj)

        if not legal_entity:
            raise CustomerNotFound

        return legal_entity

    async def update_legal_entity(self, id: int, legal_entity: LegalEntityUpdate) -> LegalEntity:
        updated_legal_entity = legal_entity.model_dump(exclude_unset=True)

        result = await self.repo.update(id, updated_legal_entity)

        if not result:
            raise CustomerNotFound

        return result

    async def delete_legal_entity(self, id: int) -> None:
        result = await self.repo.delete(id)

        if not result:
            raise CustomerNotFound
