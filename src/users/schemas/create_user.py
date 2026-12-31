from pydantic import BaseModel, ConfigDict, Field, EmailStr


class CreateUserDto(BaseModel):

    username: str = Field(
        description="The username of the user",
        examples=["marv"]
    )

    email: EmailStr = Field(
        description="The email of the user",
        examples=["marv@example.com"]
    )

    password: str = Field(
        description="The password of the user",
        examples=["password123"]
    )