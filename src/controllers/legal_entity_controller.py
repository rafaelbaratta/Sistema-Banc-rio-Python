from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_db
from src.repositories.legal_entity_repository import LegalEntityRepository
from src.schemas.customer_schema import LegalEntityCreate, LegalEntityUpdate
from src.security import login_required
from src.services.legal_entity_service import LegalEntityService
from src.views.customer_view import LegalEntityResponse, LegalEntitySmallResponse

router = APIRouter(
    prefix="/customer/legal-entity", tags=["Customers - Legal Entity"], dependencies=[Depends(login_required)]
)


def get_legal_entity_service(db: AsyncSession = Depends(get_db)):
    repo = LegalEntityRepository(db)
    service = LegalEntityService(repo)
    return service


@router.post(
    "/",
    summary="Adicionar Cliente PJ",
    status_code=status.HTTP_201_CREATED,
    response_model=LegalEntityResponse,
)
async def post_legal_entity(
    legal_entity: LegalEntityCreate, service: LegalEntityService = Depends(get_legal_entity_service)
):
    return await service.register_legal_entity(legal_entity)


@router.get(
    "/",
    summary="Consultar todos Clientes PJ",
    status_code=status.HTTP_200_OK,
    response_model=List[LegalEntityResponse],
)
async def get_all_legal_entities(
    limit: int = 50, offset: int = 0, service: LegalEntityService = Depends(get_legal_entity_service)
):
    return await service.read_all_legal_entities(limit, offset)


@router.get(
    "/id/{id}",
    summary="Consultar Cliente PJ por ID",
    status_code=status.HTTP_200_OK,
    response_model=LegalEntityResponse,
)
async def get_legal_entity_by_id(id: int, service: LegalEntityService = Depends(get_legal_entity_service)):
    return await service.read_legal_entity_by_id(id)


@router.get(
    "/cnpj/{cnpj}",
    summary="Consultar Cliente PJ por CNPJ",
    status_code=status.HTTP_200_OK,
    response_model=LegalEntitySmallResponse,
)
async def get_legal_entity_by_cnpj(cnpj: str, service: LegalEntityService = Depends(get_legal_entity_service)):
    return await service.read_legal_entity_by_cnpj(cnpj)


@router.patch(
    "/{id}",
    summary="Atualizar Cliente PJ por ID",
    status_code=status.HTTP_200_OK,
    response_model=LegalEntityResponse,
)
async def patch_legal_entity(
    id: int, legal_entity: LegalEntityUpdate, service: LegalEntityService = Depends(get_legal_entity_service)
):
    return await service.update_legal_entity(id, legal_entity)


@router.delete(
    "/{id}",
    summary="Excluir Cliente PJ por ID",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_legal_entity(id: int, service: LegalEntityService = Depends(get_legal_entity_service)):
    await service.delete_legal_entity(id)
