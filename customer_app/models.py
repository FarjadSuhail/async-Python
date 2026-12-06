# runtime validation functionality. 

## By inheriting from BaseModel, the Product class gains Pydantic's runtime validation functionality.

## Pydantic provides Field to define additional validation rules.
from pydantic import BaseModel, Field, EmailStr, field_validator

class Product(BaseModel):
    name: str
    price: float

# class Customer(BaseModel):
#     name: str = Field(min_length=2,max_length=50)
#     email: EmailStr
#     age: int = Field(ge=18, le=120)
#     city: str = "Unknown"
#     experience: int | None = None


class Customer(BaseModel):
   name: str = Field(min_length=2, max_length=50)

@field_validator("name", mode="before")
@classmethod
def validate_name(cls, value: str) -> str:
    if isinstance(value, str):
        if not value.strip():
            raise ValueError("Name cannot be blank")
        return value.strip()
    return value


    email: EmailStr
    age: int = Field(ge=18, le=120)
    city: str = "Unknown"
    experience: int | None = None



    