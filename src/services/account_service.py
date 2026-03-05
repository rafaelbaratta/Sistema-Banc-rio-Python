from typing import List, Union

from src.models.current_account_model import CurrentAccount
from src.models.savings_account_model import SavingsAccount


class AccountService:
    def __init__(self, repo):
        self.repo = repo

    async def read_all_accounts(self, limit: int, offset: int) -> List[Union[CurrentAccount, SavingsAccount]]:
        return await self.repo.read_all(limit, offset)
