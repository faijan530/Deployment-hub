
from typing import Literal

from pydantic import BaseModel, EmailStr, Field, ValidationError


class UserInput(BaseModel):
    age: int = Field(ge=13, le=100)
    email: EmailStr
    tone: Literal["friendly", "professional", "formal"]


def validate_user_data(age, email, tone):

    try:
        user = UserInput(
            age=age,
            email=email,
            tone=tone
        )

        return True, user.model_dump()

    except ValidationError as error:
        return False, error.errors()
