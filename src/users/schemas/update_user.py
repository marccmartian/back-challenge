from pydantic import BaseModel, ConfigDict, Field, EmailStr


class UpdateUserDto(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "username": "johndoe",
                "email": "john@example.com",
                "password": "newpassword123",
            }
        }
    )

    username: str | None = Field(default=None, description="The username of the user")
    email: EmailStr | None = Field(default=None, description="The email of the user")
    password: str | None = Field(default=None, description="The password of the user")