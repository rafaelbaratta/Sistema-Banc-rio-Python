from typing import List

from sqlalchemy.exc import IntegrityError

from src.exceptions import CPFAlreadyExists, CustomerNotFound, EmailAlreadyExists, PhoneAlreadyExists
from src.models.address_model import Address
from src.models.natural_person_model import NaturalPerson
from src.schemas.customer_schema import NaturalPersonCreate, NaturalPersonUpdate


class NaturalPersonService:

    def __init__(self, repo):
        self.repo = repo

    async def register_natural_person(self, natural_person: NaturalPersonCreate) -> NaturalPerson:
        new_natural_person = NaturalPerson(
            name=natural_person.name,
            cpf=natural_person.cpf,
            email=natural_person.email,
            phone=natural_person.phone,
            birth_date=natural_person.birth_date,
            address=Address(**natural_person.address.model_dump()),
        )

        try:
            return await self.repo.save(new_natural_person)
        except IntegrityError as e:
            orig = str(e.orig)
            if "cpf" in orig:
                raise CPFAlreadyExists
            elif "phone" in orig:
                raise PhoneAlreadyExists
            elif "email" in orig:
                raise EmailAlreadyExists
            else:
                raise

    async def read_all_natural_people(self, limit: int, offset: int) -> List[NaturalPerson]:
        return await self.repo.read_all(limit, offset)

    async def read_natural_person_by_id(self, id: int) -> NaturalPerson:
        natural_person = await self.repo.read_by_id(id)

        if not natural_person:
            raise CustomerNotFound

        return natural_person

    async def read_natural_person_by_cpf(self, cpf: str) -> NaturalPerson:
        natural_person = await self.repo.read_by_cpf(cpf)

        if not natural_person:
            raise CustomerNotFound

        return natural_person

    async def update_natural_person(self, id: int, natural_person: NaturalPersonUpdate) -> NaturalPerson:
        updated_natural_person = natural_person.model_dump(exclude_unset=True)

        result = await self.repo.update(id, updated_natural_person)

        if not result:
            raise CustomerNotFound

        return result

    async def delete_natural_person(self, id: int) -> None:
        result = await self.repo.delete(id)

        if not result:
            raise CustomerNotFound
