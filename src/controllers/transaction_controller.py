from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db
from src.repositories.account_repository import AccountRepository
from src.repositories.transaction_repository import TransactionRepository
from src.schemas.transaction_schema import TransactionCreate, TransferCreate
from src.security import login_required
from src.services.transaction_service import TransactionService
from src.views.transaction_view import TransactionResponse

router = APIRouter(prefix="/transaction", tags=["Transactions"], dependencies=[Depends(login_required)])


def get_transaction_service(db: AsyncSession = Depends(get_db)):
    account_repo = AccountRepository(db)
    transaction_repo = TransactionRepository(db)
    service = TransactionService(account_repo, transaction_repo)
    return service


@router.post(
    "/",
    summary="Realizar Transação",
    status_code=status.HTTP_201_CREATED,
    response_model=TransactionResponse,
)
async def post_transaction(
    transaction: TransactionCreate, service: TransactionService = Depends(get_transaction_service)
):
    return await service.create_transaction(transaction)


@router.post(
    "/transfer/",
    summary="Realizar Transferência",
    status_code=status.HTTP_201_CREATED,
    response_model=List[TransactionResponse],
)
async def post_transfer(
    transfer: TransferCreate,
    service: TransactionService = Depends(get_transaction_service),
):
    return await service.create_transfer(transfer)


@router.get(
    "/",
    summary="Listar Transações",
    status_code=status.HTTP_200_OK,
    response_model=List[TransactionResponse],
)
async def get_transaction(
    limit: int = 50, offset: int = 0, service: TransactionService = Depends(get_transaction_service)
):
    return await service.read_all_transactions(limit, offset)


@router.get(
    "/account/{account_id}",
    summary="Listar Transações por Contas",
    status_code=status.HTTP_200_OK,
    response_model=List[TransactionResponse],
)
async def get_transaction_by_account(
    account_id: int, limit: int = 50, offset: int = 0, service: TransactionService = Depends(get_transaction_service)
):
    return await service.read_transactions_by_account(account_id, limit, offset)
