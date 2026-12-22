from pydantic import BaseModel, ConfigDict, Field, EmailStr


class UserResponseDto(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int = Field(description="The unique identifier of the user", examples=[1])
    username: str = Field(description="The username of the user", examples=["johndoe"])
    email: EmailStr = Field(description="The email of the user", examples=["john@example.com"])