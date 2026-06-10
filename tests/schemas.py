from pydantic.v1 import BaseModel


class UserSchema(BaseModel):
    name: str
    age: int
