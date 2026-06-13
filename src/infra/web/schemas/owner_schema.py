from pydantic import BaseModel


class OwnerResponse(BaseModel):
    id: int

    model_config = {"from_attributes": True}
