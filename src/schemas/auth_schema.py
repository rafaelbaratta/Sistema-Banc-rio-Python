from pydantic import BaseModel


class LoginCreate(BaseModel):
    user_id: int
