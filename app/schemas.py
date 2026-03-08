from pydantic import BaseModel, EmailStr, Field, conint, constr, field_validator


class UserCreate(BaseModel):
    name: str
    age: int = Field(..., gt=0, le=120)

    @field_validator("name")
    @classmethod
    def name_must_not_be_empty(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("name must not be empty")
        return value


class UserResponse(BaseModel):
    name: str
    age: int


class RegisterUser(BaseModel):
    name: constr(pattern=r"^[A-Za-z]+$")
    age: conint(gt=0)
    email: EmailStr

