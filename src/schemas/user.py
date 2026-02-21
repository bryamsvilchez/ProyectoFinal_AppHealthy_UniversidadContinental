from pydantic import BaseModel, EmailStr, Field
from uuid import UUID
from datetime import datetime
from typing import Optional

class UserBase(BaseModel):
    name: str = Field(..., max_length=255)
    email: Optional[EmailStr] = None

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None

class UserResponse(UserBase):
    id: UUID = Field(alias="profiles_id")
    firebase_uid: str
    created_at: datetime = Field(alias="prof_created_at")
    name: str = Field(alias="prof_name")
    email: Optional[EmailStr] = Field(None, alias="prof_email")

    model_config = {"from_attributes": True, "populate_by_name": True}
