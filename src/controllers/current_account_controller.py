from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db
from src.repositories.current_account_repository import CurrentAccountRepository
from src.repositories.customer_repository import CustomerRepository
from src.schemas.account_schema import CurrentAccountCreate, CurrentAccountUpdate
from src.security import login_required
from src.services.current_account_service import CurrentAccountService
from src.views.account_view import AccountSmallResponse, CurrentAccountResponse

router = APIRouter(
    prefix="/account/current-account", tags=["Accounts - Current Account"], dependencies=[Depends(login_required)]
)


def get_current_account_service(db: AsyncSession = Depends(get_db)):
    account_repo = CurrentAccountRepository(db)
    customer_repo = CustomerRepository(db)
    service = CurrentAccountService(account_repo, customer_repo)
    return service


@router.post(
    "/",
    summary="Criar Conta Corrente",
    status_code=status.HTTP_201_CREATED,
    response_model=CurrentAccountResponse,
)
async def post_current_account(
    current_account: CurrentAccountCreate, service: CurrentAccountService = Depends(get_current_account_service)
):
    return await service.create_current_account(current_account)


@router.get(
    "/",
    summary="Consultar todas Contas Correntes",
    status_code=status.HTTP_200_OK,
    response_model=List[CurrentAccountResponse],
)
async def get_all_current_accounts(
    limit: int = 50, offset: int = 0, service: CurrentAccountService = Depends(get_current_account_service)
):
    return await service.read_all_current_accounts(limit, offset)


@router.get(
    "/id/{id}",
    summary="Consultar Conta Corrente por ID",
    status_code=status.HTTP_200_OK,
    response_model=CurrentAccountResponse,
)
async def get_current_account_by_id(id: int, service: CurrentAccountService = Depends(get_current_account_service)):
    return await service.read_current_account_by_id(id)


@router.get(
    "/number/{number}",
    summary="Consultar Conta Corrente por número da conta",
    status_code=status.HTTP_200_OK,
    response_model=AccountSmallResponse,
)
async def get_current_account_by_number(
    number: str, service: CurrentAccountService = Depends(get_current_account_service)
):
    return await service.read_current_account_by_number(number)


@router.patch(
    "/{id}",
    summary="Atualizar Conta Corrente por ID",
    status_code=status.HTTP_200_OK,
    response_model=CurrentAccountResponse,
)
async def patch_current_account(
    id: int,
    current_account: CurrentAccountUpdate,
    service: CurrentAccountService = Depends(get_current_account_service),
):
    return await service.update_current_account(id, current_account)


@router.delete(
    "/{id}",
    summary="Deletar Conta Corrente por ID",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_current_account(id: int, service: CurrentAccountService = Depends(get_current_account_service)):
    await service.delete_current_account(id)
