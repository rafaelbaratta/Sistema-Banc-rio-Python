from typing import List, Union

from pydantic import PositiveFloat
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import with_polymorphic

from src.models.account_model import Account
from src.models.current_account_model import CurrentAccount
from src.models.savings_account_model import SavingsAccount


class AccountRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def read_by_id(self, id: int) -> Account:
        poly = with_polymorphic(Account, [CurrentAccount, SavingsAccount])
        account = (await self.session.execute(select(poly).filter_by(id=id))).scalars().first()
        return account

    async def read_all(self, limit: int, offset: int) -> List[Union[CurrentAccount, SavingsAccount]]:
        poly = with_polymorphic(Account, [CurrentAccount, SavingsAccount])
        query = select(poly).limit(limit).offset(offset)
        result = await self.session.execute(query)
        return result.scalars().all()

    async def update_balance(self, account_id: int, new_balance: PositiveFloat):
        account = (await self.session.execute(select(Account).filter_by(id=account_id))).scalars().first()
        setattr(account, "balance", new_balance)
        await self.session.commit()
        await self.session.refresh(account)
