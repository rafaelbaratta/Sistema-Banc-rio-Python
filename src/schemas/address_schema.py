from pydantic import BaseModel, Field, field_validator

from src.utils.validations import Validations


class AddressSchema(BaseModel):
    zip_code: str = Field(..., min_length=8, max_length=8)
    complement: str | None = Field(default=None, max_length=255)
    number: str = Field(..., max_length=6)
    street: str = Field(..., max_length=255)
    neighborhood: str = Field(..., max_length=255)
    city: str = Field(..., max_length=255)
    state: str = Field(..., min_length=2, max_length=2)

    @field_validator("zip_code")
    @classmethod
    def validate_zip_code(cls, value):
        if not value.isdigit():
            raise ValueError("Zip Code must contain just numbers")
        return value

    @field_validator("number")
    @classmethod
    def validate_house_number(cls, value):
        if not value.isdigit():
            raise ValueError("House number must contain just numbers")
        return value

    @field_validator("state")
    @classmethod
    def validate_state(cls, value):
        if not Validations.state_valid(value):
            raise ValueError("State acronym is not valid")
        return value


class AddressUpdateSchema(BaseModel):
    zip_code: str | None = Field(default=None, min_length=8, max_length=8)
    complement: str | None = Field(default=None, max_length=255)
    number: str | None = Field(default=None, max_length=6)
    street: str | None = Field(default=None, max_length=255)
    neighborhood: str | None = Field(default=None, max_length=255)
    city: str | None = Field(default=None, max_length=255)
    state: str | None = Field(default=None, min_length=2, max_length=2)

    @field_validator("zip_code")
    @classmethod
    def validate_zip_code(cls, value):
        if value is not None and not value.isdigit():
            raise ValueError("Zip Code must contain just numbers")
        return value

    @field_validator("number")
    @classmethod
    def validate_house_number(cls, value):
        if value is not None and not value.isdigit():
            raise ValueError("House number must contain just numbers")
        return value

    @field_validator("state")
    @classmethod
    def validate_state(cls, value):
        if value is not None and not Validations.state_valid(value):
            raise ValueError("State acronym is not valid")
        return value
