from typing import List, Union

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db
from src.repositories.account_repository import AccountRepository
from src.security import login_required
from src.services.account_service import AccountService
from src.views.account_view import CurrentAccountResponse, SavingsAccountResponse

router = APIRouter(prefix="/account", tags=["Accounts"], dependencies=[Depends(login_required)])


def get_account_service(db: AsyncSession = Depends(get_db)):
    repo = AccountRepository(db)
    service = AccountService(repo)
    return service


@router.get(
    "/",
    summary="Consultar todas Contas",
    status_code=status.HTTP_200_OK,
    response_model=List[Union[CurrentAccountResponse, SavingsAccountResponse]],
)
async def get_all_accounts(limit: int = 50, offset: int = 0, service: AccountService = Depends(get_account_service)):
    return await service.read_all_accounts(limit, offset)
