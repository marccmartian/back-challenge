from pydantic import BaseModel, ConfigDict, Field, EmailStr


class CreateUserDto(BaseModel):
    model_config = ConfigDict(json_schema_extra={
        "example": {
            "username": "marvin",
            "email": "marvin@example.com",
            "password": "password123",
        }
    })

    username: str = Field(description="The username of the user")
    email: EmailStr = Field(description="The email of the user")
    password: str = Field(description="The password of the user")