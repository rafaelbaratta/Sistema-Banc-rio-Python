from pydantic import BaseModel, ConfigDict, Field


class AddressResponse(BaseModel):
    zip_code: str
    complement: str | None
    number: str
    street: str
    neighborhood: str
    city: str
    state: str

    model_config = ConfigDict(from_attributes=True)
