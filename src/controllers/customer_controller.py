from typing import List, Union

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db
from src.repositories.customer_repository import CustomerRepository
from src.security import login_required
from src.services.customer_service import CustomerService
from src.views.customer_view import LegalEntityResponse, NaturalPersonResponse

router = APIRouter(prefix="/customer", tags=["Customer"], dependencies=[Depends(login_required)])


def get_customer_service(db: AsyncSession = Depends(get_db)):
    repo = CustomerRepository(db)
    service = CustomerService(repo)
    return service


@router.get(
    "/",
    summary="Consultar todos Clientes",
    status_code=status.HTTP_200_OK,
    response_model=List[Union[NaturalPersonResponse, LegalEntityResponse]],
)
async def get_all_customers(limit: int = 50, offset: int = 0, service: CustomerService = Depends(get_customer_service)):
    return await service.read_all_customers(limit, offset)
