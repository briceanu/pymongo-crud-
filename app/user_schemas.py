
import re
from typing import Annotated

from pydantic import BaseModel, EmailStr, Field, field_validator, model_validator

from app.user_enums import UserEnum


def check_password(value: str) -> str:
    """
    The validate_password function is used to check some
    constrains in the password submited by the user like
    password's length, to include one letter and to contain
    at least one number
    """
    if len(value) < 6:
        raise ValueError("Password must be at least 6 characters long.")
    if not re.search(r"[A-Za-z]", value):
        raise ValueError("Password must include at least one letter.")
    if not re.search(r"\d", value):
        raise ValueError("Password must contain at least one number.")
    return value


class UserSignUpSchemaIn(BaseModel):
    username: Annotated[str, Field(
        max_length=50, description="the name of the user")]

    email: Annotated[EmailStr, Field(description="the email of the user")]
    password: Annotated[
        str, Field(max_length=50, description="the password of the user")
    ]
    confirm_password: Annotated[
        str, Field(max_length=50, description="the password of the user")
    ]
    scopes: Annotated[
        list[UserEnum], Field(description="the scope of the user:  admin/user")
    ]
    age: Annotated[int, Field(
        ge=18, le=70, description="The age of the user (must be between 18 and 80)")]

    @field_validator("password")
    @classmethod
    def validate_password(cls, value):
        return check_password(value)

    @model_validator(mode="before")
    @classmethod
    def validate(cls, value):
        if value["password"] != value["confirm_password"]:
            raise ValueError("Passwords do not match.")
        return value


class UserCreatedSchemaOut(BaseModel):
    success: str = Field(..., example="your account has been created",
                         description="Success message for the operation")
    user_id: str = Field(..., example="69712879a84a8c09b565a91d",
                         description="The ID of the newly created user")


class UserSchemaOut(BaseModel):
    id: str = Field(..., description="User ID as string")
    username: str = Field(..., description="The username of the user")
    email: str = Field(..., description="The email of the user")
    age: int = Field(..., description="The age of the user")
    scopes: list[str] = Field()


class UpdateAgeSchemaOut(BaseModel):
    success: str


class RemoveUserSchemaOut(BaseModel):
    success: str


class TransactionOut(BaseModel):
    success: str
