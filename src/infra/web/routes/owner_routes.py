from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.use_cases.list_owners import ListOwnersUseCase
from infra.web.dependencies import get_db, get_owner_repository
from infra.web.schemas.owner_schema import OwnerResponse


router = APIRouter(prefix="/owners", tags=["owners"])


@router.get("", response_model=list[OwnerResponse], status_code=200)
def list_owners(db: Annotated[Session, Depends(get_db)]):
    owners = ListOwnersUseCase(get_owner_repository(db)).execute()
    return [OwnerResponse.model_validate(owner) for owner in owners]
