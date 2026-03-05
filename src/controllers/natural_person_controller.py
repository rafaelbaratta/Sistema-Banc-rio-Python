from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db
from src.repositories.natural_person_repository import NaturalPersonRepository
from src.schemas.customer_schema import NaturalPersonCreate, NaturalPersonUpdate
from src.security import login_required
from src.services.natural_person_service import NaturalPersonService
from src.views.customer_view import NaturalPersonResponse, NaturalPersonSmallResponse

router = APIRouter(
    prefix="/customer/natural-person", tags=["Customers - Natural Person"], dependencies=[Depends(login_required)]
)


def get_natural_person_service(db: AsyncSession = Depends(get_db)):
    repo = NaturalPersonRepository(db)
    service = NaturalPersonService(repo)
    return service


@router.post(
    "/",
    summary="Adicionar Cliente PF",
    status_code=status.HTTP_201_CREATED,
    response_model=NaturalPersonResponse,
)
async def post_natural_person(
    natural_person: NaturalPersonCreate, service: NaturalPersonService = Depends(get_natural_person_service)
):
    return await service.register_natural_person(natural_person)


@router.get(
    "/",
    summary="Consultar todos Clientes PF",
    status_code=status.HTTP_200_OK,
    response_model=List[NaturalPersonResponse],
)
async def get_all_natural_people(
    limit: int = 50, offset: int = 0, service: NaturalPersonService = Depends(get_natural_person_service)
):
    return await service.read_all_natural_people(limit, offset)


@router.get(
    "/id/{id}",
    summary="Consultar Cliente PF por ID",
    status_code=status.HTTP_200_OK,
    response_model=NaturalPersonResponse,
)
async def get_natural_person_by_id(id: int, service: NaturalPersonService = Depends(get_natural_person_service)):
    return await service.read_natural_person_by_id(id)


@router.get(
    "/cpf/{cpf}",
    summary="Consultar Cliente PF por CPF",
    status_code=status.HTTP_200_OK,
    response_model=NaturalPersonSmallResponse,
)
async def get_natural_person_by_cpf(cpf: str, service: NaturalPersonService = Depends(get_natural_person_service)):
    return await service.read_natural_person_by_cpf(cpf)


@router.patch(
    "/{id}",
    summary="Atualizar Cliente PF por ID",
    status_code=status.HTTP_200_OK,
    response_model=NaturalPersonResponse,
)
async def patch_natural_person(
    id: int, natural_person: NaturalPersonUpdate, service: NaturalPersonService = Depends(get_natural_person_service)
):
    return await service.update_natural_person(id, natural_person)


@router.delete(
    "/{id}",
    summary="Excluir Cliente PF por ID",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_natural_person(id: int, service: NaturalPersonService = Depends(get_natural_person_service)):
    await service.delete_natural_person(id)
