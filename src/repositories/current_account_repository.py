from typing import List

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from src.models.current_account_model import CurrentAccount


class CurrentAccountRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, current_account: CurrentAccount) -> CurrentAccount:
        self.session.add(current_account)
        await self.session.commit()
        await self.session.refresh(current_account)
        return current_account

    async def read_all(self, limit: int, offset: int) -> List[CurrentAccount]:
        query = select(CurrentAccount).limit(limit).offset(offset)
        result = await self.session.execute(query)
        return result.scalars().all()

    async def read_by_id(self, id: int) -> CurrentAccount:
        current_account = (await self.session.execute(select(CurrentAccount).filter_by(id=id))).scalars().first()
        return current_account

    async def read_by_number(self, number: str) -> CurrentAccount:
        current_account = (
            await self.session.execute(
                select(CurrentAccount.id, CurrentAccount.agency, CurrentAccount.owner_id).filter_by(number=number)
            )
        ).first()
        return current_account

    async def update(self, id: int, updated_ca: dict) -> CurrentAccount:
        current_account = await self.read_by_id(id)

        if not current_account:
            return False

        for key, value in updated_ca.items():
            setattr(current_account, key, value)

        await self.session.commit()
        await self.session.refresh(current_account)

        return current_account

    async def delete(self, id: int) -> bool:
        current_account = (await self.session.execute(select(CurrentAccount).filter_by(id=id))).scalars().first()

        if not current_account:
            return False

        await self.session.delete(current_account)
        await self.session.commit()

        return True

    async def update_number(self, id: int, number: str) -> bool:
        current_account = await self.read_by_id(id)

        if not current_account:
            return False

        setattr(current_account, "number", number)

        await self.session.commit()
        await self.session.refresh(current_account)

        return True
