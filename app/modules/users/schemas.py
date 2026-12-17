from pydantic import BaseModel, EmailStr, Field

class UserCreateSchema(BaseModel):
    username: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    
class UserResponseSchema(BaseModel):
    id: int
    username: str
    email: EmailStr