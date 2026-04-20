from pydantic import BaseModel

class UserBase(BaseModel):
    username: str

# Schema untuk request saat registrasi (butuh password)
class UserCreate(UserBase):
    password: str

# Schema untuk response (password tidak dikembalikan demi keamanan)
class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True