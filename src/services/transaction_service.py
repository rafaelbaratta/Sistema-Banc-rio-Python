from typing import List

from src.exceptions import AccountNotFound, InvalidTransfer, LimitExceeded, NotEnoughMoney
from src.models.account_model import Account
from src.models.current_account_model import CurrentAccount
from src.models.transaction_model import Transaction
from src.schemas.transaction_schema import TransactionCreate, TransferCreate
from src.utils.enums import TransactionType


class TransactionService:

    def __init__(self, account_repo, transaction_repo):
        self.account_repo = account_repo
        self.transaction_repo = transaction_repo

    async def create_transaction(self, transaction: TransactionCreate) -> Transaction:
        account = await self.account_repo.read_by_id(transaction.account_id)

        if not account:
            raise AccountNotFound

        new_transaction = Transaction(
            account_id=transaction.account_id,
            transaction_type=transaction.transaction_type,
            amount=transaction.amount,
        )

        await self.update_account_balance(account, transaction)

        return await self.transaction_repo.save(new_transaction)

    async def create_transfer(self, transfer: TransferCreate) -> List[Transaction]:
        origin_account = await self.account_repo.read_by_id(transfer.origin_account_id)
        destination_account = await self.account_repo.read_by_id(transfer.destination_account_id)

        if not origin_account or not destination_account:
            raise AccountNotFound

        if origin_account == destination_account:
            raise InvalidTransfer

        new_transfer_in = Transaction(
            account_id=transfer.destination_account_id,
            transaction_type=TransactionType.TRANSFER_IN,
            amount=transfer.amount,
        )

        new_transfer_out = Transaction(
            account_id=transfer.origin_account_id,
            transaction_type=TransactionType.TRANSFER_OUT,
            amount=transfer.amount,
        )

        await self.update_account_balance(origin_account, new_transfer_out)
        await self.update_account_balance(destination_account, new_transfer_in)

        transaction_transfer_in = await self.transaction_repo.save(new_transfer_in)
        transaction_transfer_out = await self.transaction_repo.save(new_transfer_out)

        return [transaction_transfer_in, transaction_transfer_out]

    async def read_all_transactions(self, limit: int, offset: int) -> List[Transaction]:
        return await self.transaction_repo.read_all(limit, offset)

    async def read_transactions_by_account(self, account_id: int, limit: int, offset: int) -> List[Transaction]:
        return await self.transaction_repo.read_by_account(account_id, limit, offset)

    async def update_account_balance(self, account: Account, transaction: Transaction):

        if transaction.transaction_type in (
            TransactionType.WITHDRAWAL,
            TransactionType.TRANSFER_OUT,
            TransactionType.PAYMENT,
        ):
            if isinstance(account, CurrentAccount):
                if transaction.amount > float(account.limit):
                    raise LimitExceeded

            balance = float(account.balance) - transaction.amount

            if balance < 0:
                raise NotEnoughMoney

        else:
            balance = float(account.balance) + transaction.amount

        await self.account_repo.update_balance(transaction.account_id, balance)
