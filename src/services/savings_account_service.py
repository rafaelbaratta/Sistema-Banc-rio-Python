from typing import List

from src.exceptions import AccountNotFound, CustomerNotFound
from src.models.savings_account_model import SavingsAccount
from src.schemas.account_schema import SavingsAccountCreate, SavingsAccountUpdate
from src.utils.enums import AccountType


class SavingsAccountService:

    def __init__(self, account_repo, customer_repo):
        self.account_repo = account_repo
        self.customer_repo = customer_repo

    async def create_savings_account(self, savings_account: SavingsAccountCreate) -> SavingsAccount:
        customer = await self.customer_repo.read_by_id(savings_account.owner_id)

        if not customer:
            raise CustomerNotFound

        new_savings_account = SavingsAccount(
            number="0",
            app_password=savings_account.app_password,
            account_password=savings_account.account_password,
            account_type=AccountType.SAVINGS,
            owner_id=savings_account.owner_id,
            annual_percentage_yield=savings_account.annual_percentage_yield,
        )

        saved_account = await self.account_repo.save(new_savings_account)
        await self.account_repo.update_number(saved_account.id, str(1000000 + saved_account.id))

        return await self.account_repo.read_by_id(saved_account.id)

    async def read_all_savings_accounts(self, limit: int, offset: int) -> List[SavingsAccount]:
        return await self.account_repo.read_all(limit, offset)

    async def read_savings_account_by_id(self, id: int) -> SavingsAccount:
        savings_account = await self.account_repo.read_by_id(id)

        if not savings_account:
            raise AccountNotFound

        return savings_account

    async def read_savings_account_by_number(self, number: str) -> SavingsAccount:
        savings_account = await self.account_repo.read_by_number(number)

        if not savings_account:
            raise AccountNotFound

        return savings_account

    async def update_savings_account(self, id: int, savings_account: SavingsAccountUpdate) -> SavingsAccount:
        updated_savings_account = savings_account.model_dump(exclude_unset=True)

        result = await self.account_repo.update(id, updated_savings_account)

        if not result:
            raise AccountNotFound

        return result

    async def delete_savings_account(self, id: int) -> None:
        result = await self.account_repo.delete(id)

        if not result:
            raise AccountNotFound
