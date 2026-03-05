from typing import List

from src.exceptions import AccountNotFound, CustomerNotFound
from src.models.current_account_model import CurrentAccount
from src.schemas.account_schema import CurrentAccountCreate, CurrentAccountUpdate
from src.utils.enums import AccountType


class CurrentAccountService:

    def __init__(self, account_repo, customer_repo):
        self.account_repo = account_repo
        self.customer_repo = customer_repo

    async def create_current_account(self, current_account: CurrentAccountCreate) -> CurrentAccount:
        customer = await self.customer_repo.read_by_id(current_account.owner_id)

        if not customer:
            raise CustomerNotFound

        new_current_account = CurrentAccount(
            number="0",
            app_password=current_account.app_password,
            account_password=current_account.account_password,
            account_type=AccountType.CURRENT,
            owner_id=current_account.owner_id,
            limit=current_account.limit,
            maintenance_fee=current_account.maintenance_fee,
        )

        saved_account = await self.account_repo.save(new_current_account)
        await self.account_repo.update_number(saved_account.id, str(1000000 + saved_account.id))

        return await self.account_repo.read_by_id(saved_account.id)

    async def read_all_current_accounts(self, limit: int, offset: int) -> List[CurrentAccount]:
        return await self.account_repo.read_all(limit, offset)

    async def read_current_account_by_id(self, id: int) -> CurrentAccount:
        current_account = await self.account_repo.read_by_id(id)

        if not current_account:
            raise AccountNotFound

        return current_account

    async def read_current_account_by_number(self, number: str) -> CurrentAccount:
        current_account = await self.account_repo.read_by_number(number)

        if not current_account:
            raise AccountNotFound

        return current_account

    async def update_current_account(self, id: int, current_account: CurrentAccountUpdate) -> CurrentAccount:
        updated_current_account = current_account.model_dump(exclude_unset=True)

        result = await self.account_repo.update(id, updated_current_account)

        if not result:
            raise AccountNotFound

        return result

    async def delete_current_account(self, id: int) -> None:
        result = await self.account_repo.delete(id)

        if not result:
            raise AccountNotFound
