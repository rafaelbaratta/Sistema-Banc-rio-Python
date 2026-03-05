from typing import List

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from src.models.transaction_model import Transaction


class TransactionRepository:

    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, transaction: Transaction) -> Transaction:
        self.session.add(transaction)
        await self.session.commit()
        await self.session.refresh(transaction)
        return transaction

    async def read_all(self, limit: int, offset: int) -> List[Transaction]:
        query = select(Transaction).limit(limit).offset(offset)
        result = await self.session.execute(query)
        return result.scalars().all()

    async def read_by_account(self, account_id: int, limit: int, offset: int) -> List[Transaction]:
        query = select(Transaction).filter_by(account_id=account_id).limit(limit).offset(offset)
        result = await self.session.execute(query)
        return result.scalars().all()
