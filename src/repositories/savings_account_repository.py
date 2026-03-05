from typing import List

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from src.models.savings_account_model import SavingsAccount


class SavingsAccountRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, savings_account: SavingsAccount) -> SavingsAccount:
        self.session.add(savings_account)
        await self.session.commit()
        await self.session.refresh(savings_account)
        return savings_account

    async def read_all(self, limit: int, offset: int) -> List[SavingsAccount]:
        query = select(SavingsAccount).limit(limit).offset(offset)
        result = await self.session.execute(query)
        return result.scalars().all()

    async def read_by_id(self, id: int) -> SavingsAccount:
        savings_account = (await self.session.execute(select(SavingsAccount).filter_by(id=id))).scalars().first()
        return savings_account

    async def read_by_number(self, number: str) -> SavingsAccount:
        savings_account = (
            await self.session.execute(
                select(SavingsAccount.id, SavingsAccount.agency, SavingsAccount.owner_id).filter_by(number=number)
            )
        ).first()
        return savings_account

    async def update(self, id: int, updated_sa: dict) -> SavingsAccount:
        savings_account = await self.read_by_id(id)

        if not savings_account:
            return False

        for key, value in updated_sa.items():
            setattr(savings_account, key, value)

        await self.session.commit()
        await self.session.refresh(savings_account)

        return savings_account

    async def delete(self, id: int) -> bool:
        savings_account = (await self.session.execute(select(SavingsAccount).filter_by(id=id))).scalars().first()

        if not savings_account:
            return False

        await self.session.delete(savings_account)
        await self.session.commit()

        return True

    async def update_number(self, id: int, number: str) -> bool:
        savings_account = await self.read_by_id(id)

        if not savings_account:
            return False

        setattr(savings_account, "number", number)

        await self.session.commit()
        await self.session.refresh(savings_account)

        return True
