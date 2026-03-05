from typing import List, Union

from src.models.legal_entity_model import LegalEntity
from src.models.natural_person_model import NaturalPerson


class CustomerService:
    def __init__(self, repo):
        self.repo = repo

    async def read_all_customers(self, limit: int, offset: int) -> List[Union[NaturalPerson, LegalEntity]]:
        return await self.repo.read_all(limit, offset)
